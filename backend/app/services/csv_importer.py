import csv
import io
import re
from pathlib import Path
from typing import Optional

from sqlalchemy.orm import Session

from app.models import LearningResource, Module, Quiz, Topic, TrainingTrack


DATA_DIR = Path(__file__).resolve().parent.parent.parent / "data"
TRACK1_CSV = DATA_DIR / "Track 1 - SAP Joule Learning Path(Joule Learning Path).csv"
TRACK2_CSV = DATA_DIR / "Track 2 - SAP BTP and Clean Core Learning Path(Track 2 Learning Path).csv"

MODULE_HEADER_RE = re.compile(r"^Module\s+(\d+)\s*:\s*(.+)$", re.IGNORECASE)
URL_RE = re.compile(r"https?://[^\s\)\],\"'<>]+")
TRAILING_FORMAT_RE = re.compile(r"^(.*?)\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*$")

TRACK1_CANONICAL_MODULE_TITLES = {
    1: "Module 1: Understanding SAP Joule (Foundation)",
    2: "Module 2: Joule Across SAP Products",
    3: "Module 3: Real Business Use Cases",
    4: "Module 4: Building with Joule",
    5: "Module 5: Enterprise AI",
    6: "Module 6: Career, Future & Certification",
}


def _parse_resource_with_format(raw: str) -> tuple[str, Optional[str]]:
    text = raw.strip()
    if not text:
        return "", None
    # Track 2 resources end with format tags such as (Course), (Help doc), (Blog by SAP), (GitHub (SAP-samples))
    known_formats = [
        "Tool (SAP GitHub Pages)",
        "Tool (SAP)",
        "GitHub (SAP-samples)",
        "GitHub (SAP)",
        "Blog by SAP",
        "Splisys training document",
        "Learning journey",
        "Help doc",
        "Certification",
        "Tutorial",
        "Course",
    ]
    for fmt in known_formats:
        suffix = f"({fmt})"
        if text.endswith(suffix):
            title = text[: -len(suffix)].strip()
            return title or text, fmt
    return text, None


def _extract_urls(text: str) -> list[str]:
    if not text:
        return []
    cleaned = []
    for match in URL_RE.findall(text):
        url = match.rstrip(".;,)")
        if url not in cleaned:
            cleaned.append(url)
    return cleaned


def _get_or_create_track(
    db: Session,
    slug: str,
    code: str,
    title: str,
    subtitle: str,
    description: str,
    source_csv_filename: str,
    sort_order: int,
) -> TrainingTrack:
    track = db.query(TrainingTrack).filter(TrainingTrack.slug == slug).first()
    if not track:
        track = TrainingTrack(
            slug=slug,
            code=code,
            title=title,
            subtitle=subtitle,
            description=description,
            source_csv_filename=source_csv_filename,
            sort_order=sort_order,
        )
        db.add(track)
        db.flush()
    else:
        track.title = title
        track.subtitle = subtitle
        track.description = description
        track.source_csv_filename = source_csv_filename
        track.sort_order = sort_order
    return track


def _get_or_create_module(
    db: Session, track_id: int, module_number: int, title: str, sort_order: int
) -> Module:
    mod = (
        db.query(Module)
        .filter(Module.track_id == track_id, Module.module_number == module_number)
        .first()
    )
    if not mod:
        mod = Module(
            track_id=track_id,
            module_number=module_number,
            title=title,
            sort_order=sort_order,
        )
        db.add(mod)
        db.flush()
    else:
        mod.title = title
        mod.sort_order = sort_order
    return mod


def _sync_csv_resources(db: Session, topic: Topic, desired_resources: list[dict]) -> None:
    """Sync CSV-derived resources without deleting admin-added resources."""
    existing_csv = (
        db.query(LearningResource)
        .filter(
            LearningResource.topic_id == topic.id,
            LearningResource.resource_kind != "admin_added",
        )
        .all()
    )
    existing_keys = {(r.title, r.url or "", r.resource_kind): r for r in existing_csv}
    seen_keys = set()

    for idx, item in enumerate(desired_resources, start=1):
        key = (item["title"], item.get("url") or "", item["resource_kind"])
        seen_keys.add(key)
        if key in existing_keys:
            res = existing_keys[key]
            res.resource_format = item.get("resource_format")
            res.sort_order = idx
        else:
            db.add(
                LearningResource(
                    topic_id=topic.id,
                    title=item["title"],
                    resource_format=item.get("resource_format"),
                    url=item.get("url"),
                    resource_kind=item["resource_kind"],
                    sort_order=idx,
                )
            )

    for key, res in existing_keys.items():
        if key not in seen_keys:
            db.delete(res)


def _ensure_quiz_for_topic(db: Session, topic: Topic) -> Quiz:
    quiz = db.query(Quiz).filter(Quiz.topic_id == topic.id).first()
    if not quiz:
        quiz = Quiz(
            topic_id=topic.id,
            title=f"Assessment: {topic.topic_code} - {topic.title}",
            time_limit_minutes=15,
            questions_per_attempt=10,
            marks_per_question=10,
            passing_percentage=60,
            max_attempts=3,
            cooldown_minutes=0,
            require_admin_approval=False,
            scoring_policy="highest",
            is_active=True,
        )
        db.add(quiz)
        db.flush()
    return quiz


def import_track1_csv(db: Session, csv_text: str, filename: str = "Track 1 - SAP Joule Learning Path(Joule Learning Path).csv") -> dict:
    reader = list(csv.reader(io.StringIO(csv_text)))
    track = _get_or_create_track(
        db=db,
        slug="track-1-sap-joule",
        code="TRACK_1",
        title="SAP Joule Learning Path",
        subtitle="SAP Joule: learning path (22 resources, 6 modules)",
        description="Structured internal learning path covering SAP Joule foundations, cross-product capabilities, real business use cases, Joule Studio & Agents, Enterprise AI governance, and certification.",
        source_csv_filename=filename,
        sort_order=1,
    )

    header_idx = None
    for idx, row in enumerate(reader):
        if row and row[0].strip() == "#" and len(row) > 1 and "Topic" in row[1]:
            header_idx = idx
            break
    if header_idx is None:
        raise ValueError("Could not locate header row in Track 1 CSV.")

    current_module: Optional[Module] = None
    module_count = 0
    topic_count = 0

    for row in reader[header_idx + 1 :]:
        if not any(cell.strip() for cell in row):
            continue
        first_col = row[0].strip()
        second_col = row[1].strip() if len(row) > 1 else ""

        mod_match = MODULE_HEADER_RE.match(first_col)
        if mod_match and not second_col:
            mod_num = int(mod_match.group(1))
            mod_title = TRACK1_CANONICAL_MODULE_TITLES.get(mod_num, first_col)
            current_module = _get_or_create_module(db, track.id, mod_num, mod_title, mod_num)
            module_count += 1
            continue

        if not first_col or not second_col or current_module is None:
            continue

        topic_count += 1
        topic_code = first_col
        topic_title = second_col
        page_title = row[2].strip() if len(row) > 2 else ""
        res_format = row[3].strip() if len(row) > 3 else ""
        primary_link = row[4].strip() if len(row) > 4 else ""
        full_guide_link = row[5].strip() if len(row) > 5 else ""
        suggested_for = row[6].strip() if len(row) > 6 else ""
        notes = row[7].strip() if len(row) > 7 else ""
        sharepoint_ref = row[9].strip() if len(row) > 9 else ""

        short_desc = (
            f"Curriculum topic under {current_module.title}. "
            f"Primary reference: {page_title or topic_title} ({res_format or 'Training Resource'})."
        )
        if suggested_for:
            short_desc += f" Suggested for: {suggested_for}."

        objectives = (
            f"Understand core concepts, SAP implementation context, and practical application of '{topic_title}' "
            f"within {current_module.title}."
        )

        topic = (
            db.query(Topic)
            .filter(Topic.track_id == track.id, Topic.topic_code == topic_code)
            .first()
        )
        if not topic:
            topic = Topic(
                track_id=track.id,
                module_id=current_module.id,
                topic_code=topic_code,
                sort_order=topic_count,
                title=topic_title,
                short_description=short_desc,
                learning_objectives=objectives,
                target_audience=suggested_for or None,
                difficulty_level="Foundation" if current_module.module_number == 1 else (
                    "Advanced" if current_module.module_number in (4, 5) else "Intermediate"
                ),
                curriculum_notes=notes or None,
                sharepoint_doc_ref=sharepoint_ref or None,
                manual_estimated_minutes=10,
            )
            db.add(topic)
            db.flush()
        else:
            topic.module_id = current_module.id
            topic.sort_order = topic_count
            topic.title = topic_title
            topic.short_description = short_desc
            topic.learning_objectives = objectives
            topic.target_audience = suggested_for or None
            topic.curriculum_notes = notes or None
            topic.sharepoint_doc_ref = sharepoint_ref or None

        resources = []
        if page_title or primary_link:
            resources.append(
                {
                    "title": page_title or topic_title,
                    "resource_format": res_format or "External Resource",
                    "url": primary_link or None,
                    "resource_kind": "primary",
                }
            )
        if full_guide_link:
            guide_title = (
                "SAP Certified - Joule Studio Developer (Official SAP Certification Page)"
                if "certifications" in full_guide_link.lower()
                else f"Full Guide: {topic_title}"
            )
            guide_format = (
                "SAP Official Certification Page"
                if "certifications" in full_guide_link.lower()
                else "External Full Guide (Blog / Article)"
            )
            resources.append(
                {
                    "title": guide_title,
                    "resource_format": guide_format,
                    "url": full_guide_link,
                    "resource_kind": "full_guide",
                }
            )
        # If CSV provides a SharePoint doc reference that isn't already linked in primary_link, keep as reference without inventing a URL
        if sharepoint_ref and "sharepoint.com" not in primary_link.lower():
            resources.append(
                {
                    "title": f"Splisys Training Document (SharePoint Reference): {sharepoint_ref}",
                    "resource_format": "Splisys training document (SharePoint)",
                    "url": None,
                    "resource_kind": "sharepoint_ref",
                }
            )

        _sync_csv_resources(db, topic, resources)
        _ensure_quiz_for_topic(db, topic)

    db.commit()
    return {
        "track_slug": track.slug,
        "track_title": track.title,
        "modules_imported": module_count,
        "topics_imported": topic_count,
    }


def import_track2_csv(db: Session, csv_text: str, filename: str = "Track 2 - SAP BTP and Clean Core Learning Path(Track 2 Learning Path).csv") -> dict:
    reader = list(csv.reader(io.StringIO(csv_text)))
    track = _get_or_create_track(
        db=db,
        slug="track-2-sap-btp-clean-core",
        code="TRACK_2",
        title="SAP BTP & Clean Core Learning Path",
        subtitle="Track 2: SAP BTP & Clean Core: learning path for the ENOC team",
        description="Structured internal learning path covering Clean Core Foundations, ABAP Cloud & RAP, BTP Platform & Connectivity, Integration Suite, Side-by-Side Development, and Data & AI on BTP.",
        source_csv_filename=filename,
        sort_order=2,
    )

    header_idx = None
    for idx, row in enumerate(reader):
        if row and row[0].strip() == "#" and len(row) > 2 and "What it covers" in row[2]:
            header_idx = idx
            break
    if header_idx is None:
        raise ValueError("Could not locate header row in Track 2 CSV.")

    current_module: Optional[Module] = None
    module_count = 0
    topic_count = 0

    for row in reader[header_idx + 1 :]:
        if not any(cell.strip() for cell in row):
            continue
        first_col = row[0].strip()
        second_col = row[1].strip() if len(row) > 1 else ""

        mod_match = MODULE_HEADER_RE.match(first_col)
        if mod_match and not second_col:
            mod_num = int(mod_match.group(1))
            mod_title = first_col
            current_module = _get_or_create_module(db, track.id, mod_num, mod_title, mod_num)
            module_count += 1
            continue

        if not first_col or not second_col or current_module is None:
            continue

        topic_count += 1
        topic_code = first_col
        topic_title = second_col
        what_it_covers = row[2].strip() if len(row) > 2 else ""
        suggested_for = row[3].strip() if len(row) > 3 else ""
        level = row[4].strip() if len(row) > 4 else ""
        priority = row[5].strip() if len(row) > 5 else ""
        why = row[6].strip() if len(row) > 6 else ""
        res1 = row[7].strip() if len(row) > 7 else ""
        res2 = row[8].strip() if len(row) > 8 else ""
        res3 = row[9].strip() if len(row) > 9 else ""
        sap_cert = row[10].strip() if len(row) > 10 else ""
        notes = row[11].strip() if len(row) > 11 else ""

        objectives = what_it_covers
        if why:
            objectives = f"{what_it_covers} Business relevance: {why}"

        default_minutes = 10 if level == "Foundation" else (15 if level == "Intermediate" else 20)

        topic = (
            db.query(Topic)
            .filter(Topic.track_id == track.id, Topic.topic_code == topic_code)
            .first()
        )
        if not topic:
            topic = Topic(
                track_id=track.id,
                module_id=current_module.id,
                topic_code=topic_code,
                sort_order=topic_count,
                title=topic_title,
                short_description=what_it_covers or None,
                learning_objectives=objectives or None,
                target_audience=suggested_for or None,
                difficulty_level=level or None,
                priority=priority or None,
                business_relevance=why or None,
                certification_reference=sap_cert or None,
                curriculum_notes=notes or None,
                manual_estimated_minutes=default_minutes,
            )
            db.add(topic)
            db.flush()
        else:
            topic.module_id = current_module.id
            topic.sort_order = topic_count
            topic.title = topic_title
            topic.short_description = what_it_covers or None
            topic.learning_objectives = objectives or None
            topic.target_audience = suggested_for or None
            topic.difficulty_level = level or None
            topic.priority = priority or None
            topic.business_relevance = why or None
            topic.certification_reference = sap_cert or None
            topic.curriculum_notes = notes or None

        resources = []
        for idx_r, raw_res in enumerate([res1, res2, res3], start=1):
            if raw_res:
                r_title, r_fmt = _parse_resource_with_format(raw_res)
                # Never invent URLs that are not explicitly in the CSV!
                r_url = None
                if "api.sap.com" in topic_title.lower() and r_title == "SAP Business Accelerator Hub":
                    r_url = "https://api.sap.com"
                resources.append(
                    {
                        "title": r_title,
                        "resource_format": r_fmt or "Suggested Resource",
                        "url": r_url,
                        "resource_kind": f"reference_{idx_r}",
                    }
                )

        # Include any explicit URLs actually written in the CSV Notes column
        for note_url in _extract_urls(notes):
            resources.append(
                {
                    "title": f"Referenced Resource (from Curriculum Notes)",
                    "resource_format": "External Link (CSV Notes)",
                    "url": note_url,
                    "resource_kind": "note_link",
                }
            )

        _sync_csv_resources(db, topic, resources)
        _ensure_quiz_for_topic(db, topic)

    db.commit()
    return {
        "track_slug": track.slug,
        "track_title": track.title,
        "modules_imported": module_count,
        "topics_imported": topic_count,
    }


def detect_and_import_csv(db: Session, csv_text: str, filename: str = "uploaded.csv") -> dict:
    """Auto-detect Track 1 vs Track 2 CSV format (supports future CSV imports)."""
    sample = csv_text[:1500].lower()
    if "what it covers" in sample and "priority for enoc" in sample:
        return import_track2_csv(db, csv_text, filename=filename)
    if "topic (as in the post)" in sample or "splisys training document" in sample:
        return import_track1_csv(db, csv_text, filename=filename)
    raise ValueError(
        "Unrecognized CSV curriculum format. Expected Track 1 (SAP Joule) or Track 2 (SAP BTP & Clean Core) CSV structure."
    )


def import_all_bundled_csvs(db: Session) -> list[dict]:
    results = []
    if TRACK1_CSV.exists():
        results.append(
            import_track1_csv(db, TRACK1_CSV.read_text(encoding="utf-8-sig"), filename=TRACK1_CSV.name)
        )
    if TRACK2_CSV.exists():
        results.append(
            import_track2_csv(db, TRACK2_CSV.read_text(encoding="utf-8-sig"), filename=TRACK2_CSV.name)
        )
    return results
