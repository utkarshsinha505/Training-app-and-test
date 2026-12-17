from typing import Optional

TRACK_AUDIENCE_META = {
    "track-1-sap-joule": {
        "audience_label": "Functional / AI Business",
        "primary_focus": "Functional / AI Business",
        "track_category": "Functional / AI Business",
        "focus_description": "Functional & AI Business Track — SAP Joule adoption, business workflows, cross-product AI capabilities, and enterprise AI value.",
    },
    "track-2-sap-btp-clean-core": {
        "audience_label": "Technical / Development",
        "primary_focus": "Technical / Development",
        "track_category": "Technical / Development",
        "focus_description": "Technical & Development Track — Clean Core architecture, ABAP Cloud & RAP, SAP BTP connectivity, Integration Suite, CAP/Fiori, and AI Core.",
    },
}


def classify_topic_audience(target_audience: Optional[str], track_slug: Optional[str] = None) -> str:
    """Return the track's canonical Functional / AI Business or Technical / Development category."""
    if track_slug and track_slug in TRACK_AUDIENCE_META:
        return TRACK_AUDIENCE_META[track_slug]["track_category"]
    return "Functional / AI Business"


def get_track_audience_meta(slug: str, topics: list = None) -> dict:
    meta = TRACK_AUDIENCE_META.get(
        slug,
        {
            "audience_label": "Functional / AI Business",
            "primary_focus": "Functional / AI Business",
            "track_category": "Functional / AI Business",
            "focus_description": "",
        },
    )
    return dict(meta)
