"""Track 2 (SAP BTP & Clean Core) Scenario-Based Quiz Bank: Module 1 (1.1-1.8) & Module 2A (2.1-2.5)."""

QUESTIONS: dict[str, list[dict]] = {
    "1.1": [
        {
            "difficulty": "Foundation",
            "question": (
                "An energy company is launching a RISE with SAP S/4HANA Cloud Private Edition transformation to replace a heavily customized ECC 6.0 landscape. "
                "During the executive kickoff, the finance sponsor argues that 'clean core' simply means banning all custom ABAP code so the system stays pure standard. "
                "Several business process owners immediately push back, warning that regulatory reporting and downstream fuel-logistics differentiators cannot run on pure configuration alone. "
                "How should the lead architect accurately frame the clean core strategy to align both executives and business teams?"
            ),
            "options": {
                "A": "Clean core mandates migrating 100% of custom functionality to SAP BTP and removing every custom ABAP object from the S/4HANA Private Edition stack prior to cutover.",
                "B": "Clean core keeps the ERP upgrade-safe by staying close to standard processes, decoupling extensions via released APIs, and governing data, integrations, and operations.",
                "C": "Clean core is primarily a technical ABAP syntax guideline that governs new Fiori UI extensions while leaving data governance, interfaces, and operational jobs out of scope.",
                "D": "Clean core permits unrestricted modifications to SAP standard objects in Private Edition provided every modification is logged in Solution Manager and tested before upgrades.",
            },
            "correct": "B",
            "explanation": (
                "SAP defines clean core as a holistic ERP strategy aimed at keeping the core upgrade-safe and agile rather than enforcing zero custom code. "
                "It spans five dimensions—business processes, extensibility, data, integrations, and operations—allowing differentiating extensions when they are properly decoupled via released APIs and governed end to end."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A programme manager on a RISE with SAP Private Edition engagement is preparing the clean core governance charter for the steering committee. "
                "The draft charter currently defines KPIs only for custom code objects and SAP standard modifications, assuming the other delivery tracks do not affect clean core compliance. "
                "The SAP Enterprise Architect reviews the charter and advises that the ERP clean core strategy encompasses five distinct dimensions that must all be governed. "
                "Which combination accurately represents the five dimensions of SAP's clean core strategy?"
            ),
            "options": {
                "A": "Business processes, extensibility, data, integration, and operations across the S/4HANA landscape.",
                "B": "ABAP Cloud, SAP Fiori elements, SAP BTP, Cloud Connector, and SAP Cloud ALM operational monitoring.",
                "C": "Custom ABAP code, PFCG security roles, HANA database sizing, CTS transports, and backup recovery.",
                "D": "IMG configuration, RICEFW object inventory, end-user training, cutover management, and hypercare support.",
            },
            "correct": "A",
            "explanation": (
                "SAP's official clean core framework covers five dimensions: business processes, extensibility, data, integration, and operations. "
                "Governing only custom code neglects dirty master data, fragile point-to-point interfaces, non-standard process workarounds, and manual operational jobs that equally impede seamless upgrades."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "During a discovery workshop for an S/4HANA Cloud Private Edition migration, the IT director asks why clean core matters when Private Edition gives the customer control over upgrade timing compared to Public Edition. "
                "Historically, the company skipped ECC enhancement packs for six years because every upgrade required nine months of SPAU/SPDD adjustments and regression testing. "
                "The business now wants faster access to SAP innovations such as embedded AI, Fiori enhancements, and regular security updates without repeating massive upgrade projects. "
                "What is the primary strategic value of adopting clean core on S/4HANA Cloud Private Edition?"
            ),
            "options": {
                "A": "It eliminates the need for SAP Cloud ALM or regression testing because Private Edition upgrades become automatic zero-downtime pushes executed solely by SAP operations.",
                "B": "It entitles the customer to convert their Private Edition RISE subscription into an on-premise perpetual license without paying ongoing annual cloud infrastructure fees.",
                "C": "It allows developers to bypass ABAP transport management and deploy production hotfixes directly through SAP GUI without change-control approvals or release gating.",
                "D": "It lowers total cost of ownership and speeds innovation adoption by keeping extensions upgrade-stable, cutting remediation effort, and keeping processes cloud-ready.",
            },
            "correct": "D",
            "explanation": (
                "Even though Private Edition lets customers schedule their own release upgrades, deeply coupled modifications and undocumented dependencies make upgrades slow and expensive. "
                "A clean core minimizes upgrade-breaking remediation, reduces TCO, and enables the enterprise to adopt new S/4HANA releases and cloud innovations rapidly."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A master data lead on an S/4HANA Private Edition programme argues that cleaning up 12 years of duplicate vendor records, obsolete material masters, and unarchived transactional tables can be deferred until after go-live because clean core is an engineering concern. "
                "Meanwhile, the data migration team warns that corrupted material classifications are already forcing custom validation workarounds in procurement and inventory reports. "
                "How does the data dimension of SAP's clean core strategy address this situation?"
            ),
            "options": {
                "A": "The data dimension applies solely to SAP Datasphere replication pipelines and does not govern operational master data quality or archiving policies inside S/4HANA.",
                "B": "The data dimension requires migrating every historical ECC table verbatim into S/4HANA so that legacy custom Z-reports produce identical financial totals without changes.",
                "C": "The data dimension requires accurate, complete, consistent, and archived master and transactional data so standard processes execute reliably without custom workarounds.",
                "D": "The data dimension focuses exclusively on encrypting HANA database tables at rest and masking personally identifiable records during non-production landscape refreshes.",
            },
            "correct": "C",
            "explanation": (
                "The data dimension of clean core ensures data is accurate, up to date, consistent, complete, and governed through retention and archiving policies. "
                "Poor data quality forces teams to build custom workarounds and bloats memory footprint, directly undermining standard S/4HANA process execution and upgrade efficiency."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An integration architect is auditing 140 legacy interfaces connecting an ECC system to terminal automation, retail fuel POS systems, and banking portals ahead of a RISE with SAP Private Edition move. "
                "Over half of those interfaces rely on custom RFC function modules that directly read SAP standard tables and push flat files over custom SFTP scripts without monitoring. "
                "The integration team proposes lifting and shifting all custom RFCs as-is to save project timeline, arguing that interfaces do not modify SAP standard source code. "
                "Why does this lift-and-shift approach violate the integration dimension of clean core?"
            ),
            "options": {
                "A": "Because clean core prohibits all synchronous API calls and mandates that every third-party integration exchange asynchronous flat files via application server directories.",
                "B": "Because clean core integration relies on released APIs, events, and managed middleware like Integration Suite instead of fragile custom RFCs reading internal tables.",
                "C": "Because S/4HANA Cloud Private Edition disables the RFC protocol completely at the ABAP kernel level and cannot execute any remote-enabled custom function modules.",
                "D": "Because clean core requires every external system to authenticate through one shared dialog user ID instead of governed technical communication arrangements and tokens.",
            },
            "correct": "B",
            "explanation": (
                "The integration dimension of clean core emphasizes stable, standard, released APIs (OData, SOAP, REST, Business Events) and governed cloud middleware like SAP Integration Suite. "
                "Custom RFCs reading internal SAP tables create brittle dependencies that break during S/4HANA upgrades and lack standardized monitoring and API lifecycle governance."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An SAP Basis and operations team transitioning to S/4HANA Cloud Private Edition currently runs 300 custom background jobs scheduled manually in SM36, with custom ABAP email alerts and ad-hoc shell scripts monitoring interface failures. "
                "During an architecture review, the clean core lead flags these practices as a major gap in the operations dimension. "
                "Which operational approach aligns with SAP's clean core operations dimension in a RISE landscape?"
            ),
            "options": {
                "A": "Keeping all legacy SM36 batch chains and custom OS-level monitoring scripts unchanged while disabling SAP Cloud ALM to avoid duplicate operational incident tickets.",
                "B": "Replacing every scheduled batch process with manual foreground execution by business users so background job failures no longer disrupt system availability or SLAs.",
                "C": "Standardizing housekeeping, job automation, health monitoring, and alerting with cloud-ready tools such as SAP Cloud ALM and modern application job frameworks.",
                "D": "Granting every functional consultant SAP_ALL access in production so operational exceptions can be patched directly inside standard SAP database tables on demand.",
            },
            "correct": "C",
            "explanation": (
                "The operations dimension of clean core focuses on smooth, automated, transparent ERP operations—including proactive monitoring, standardized job management, housekeeping, and change governance using SAP Cloud ALM. "
                "Eliminating brittle custom operational scripts reduces downtime and ensures upgrades remain predictable and low-effort."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "In the Prepare phase of an SAP Activate project for S/4HANA Cloud Private Edition, a client asks whether 'clean core' means they must achieve 100% perfection across all five dimensions on day one of a brownfield system conversion. "
                "The client has 15 years of IS-Oil custom code and fears that a strict day-one clean core mandate will stall their ECC 2027 deadline. "
                "How does SAP position clean core adoption in the context of a RISE brownfield or selective data transition programme?"
            ),
            "options": {
                "A": "Clean core is a continuous journey: enforce clean core rules for all new developments immediately while progressively remediating legacy debt in planned waves.",
                "B": "Clean core applies exclusively to greenfield S/4HANA Cloud Public Edition implementations and cannot be adopted during a Private Edition brownfield system conversion.",
                "C": "Clean core requires finishing 100% legacy custom code elimination before running Software Update Manager (SUM), or SAP refuses to provision the RISE target tenant.",
                "D": "Clean core allows teams to keep creating classic core modifications for two years post-go-live and introduce governance only when the next major release is scheduled.",
            },
            "correct": "A",
            "explanation": (
                "SAP explicitly positions clean core as a continuous, measurable journey rather than an all-or-nothing day-one state for legacy conversions. "
                "Organizations stop creating new clean-core debt immediately through strict governance while classifying and progressively modernizing existing legacy extensions in prioritized waves."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A business process owner in downstream supply chain insists on replicating an old ECC custom screen flow that bypasses standard delivery split rules and updates custom Z-tables instead of standard S/4HANA status management. "
                "The development lead warns that even if the team writes the custom app using ABAP Cloud syntax, the requirement itself still damages clean core compliance. "
                "Which clean core dimension is primarily violated when an organization encodes non-standard workarounds instead of adopting standard S/4HANA capabilities?"
            ),
            "options": {
                "A": "The extensibility dimension only, because ABAP Cloud syntax is technically unable to persist custom operational records into customer-owned Z-tables on Private Edition.",
                "B": "The operations dimension only, because custom Fiori applications built with RAP cannot be monitored through SAP Cloud ALM health and exception monitoring dashboards.",
                "C": "The data dimension only, because delivery split configurations and status profiles are classified strictly as static master data records rather than process logic.",
                "D": "The business processes dimension, because clean core starts by adopting standard SAP Best Practices processes and challenging deviations before building extensions.",
            },
            "correct": "D",
            "explanation": (
                "Even technically compliant ABAP Cloud code undermines clean core if it perpetuates unnecessary non-standard business processes that duplicate or fight standard S/4HANA functionality. "
                "The business processes dimension prioritizes fit-to-standard adoption so custom extensions are reserved solely for genuine business differentiation or legal mandates."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A steering committee reviewing a RISE with SAP Private Edition roadmap wants a clear shared vocabulary across functional consultants, ABAP developers, Basis administrators, and SAP Enterprise Architects. "
                "During vendor interviews, one candidate claims that 'clean core' and 'software stack currency' are unrelated, arguing that staying on an older S/4HANA release keeps the core cleaner because fewer objects change. "
                "How should the programme architect correct this misconception?"
            ),
            "options": {
                "A": "Staying on an older S/4HANA release is indeed SAP's recommended clean core strategy because regular release upgrades introduce breaking changes to released C1 APIs.",
                "B": "Software stack currency applies exclusively to SAP BTP Cloud Foundry runtimes, whereas S/4HANA Private Edition systems are designed to stay on one release for a decade.",
                "C": "Clean core directly enables regular software stack currency—keeping releases and FPS current—because decoupled extensions make upgrades repeatable and low risk.",
                "D": "Clean core prohibits installing Feature Package Stacks (FPS) until every legacy ECC custom report has been rewritten in Node.js on SAP BTP Cloud Foundry.",
            },
            "correct": "C",
            "explanation": (
                "A core objective of clean core is keeping the ERP software stack up to date without prohibitive upgrade projects. "
                "Remaining on an outdated release accumulates technical and security debt and negates the agility benefits that clean core architecture is designed to deliver."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An oil and gas enterprise running S/4HANA Cloud Private Edition is designing a Clean Core Quality Gate integrated into its SAP Activate methodology across Prepare, Explore, Realize, and Run phases. "
                "The PMO wants to measure clean core health objectively rather than relying on subjective architect sign-offs. "
                "Which combination of governance controls best operationalizes clean core across multiple dimensions throughout the delivery lifecycle?"
            ),
            "options": {
                "A": "Rely solely on post-go-live manual code inspections conducted once per year before major upgrades so project delivery squads face zero checks during the Realize phase.",
                "B": "Block all SAP Fiori activation and retain every user on classic SAP GUI transactions so UI layouts stay identical to ECC while developers refactor backend ABAP code.",
                "C": "Delegate clean core governance exclusively to the Basis team via OS-level firewall rules and transport freeze windows without involving functional leads or architects.",
                "D": "Enforce Fit-to-Standard deviation sign-offs in Explore, automated ATC gates in Realize, standard API/Integration Suite reviews, and Cloud ALM plus archiving KPIs in Run.",
            },
            "correct": "D",
            "explanation": (
                "Effective clean core governance embeds measurable controls across all phases and dimensions: challenging process deviations in Explore, automating ABAP Test Cockpit clean-core gates in Realize, governing standard APIs for integrations, and monitoring operations and data health in Run. "
                "This prevents clean-core debt at the source rather than discovering it right before an upgrade."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "Two sister subsidiaries are joining a single RISE with SAP S/4HANA Cloud Private Edition template. "
                "Subsidiary A proposes creating direct database views over internal SAP tables and scheduling custom cleanup reports to fix inconsistent pricing records nightly. "
                "Subsidiary B proposes harmonizing pricing procedures using standard S/4HANA condition technique, cleansing condition master data before load, and exposing pricing outputs through a released OData API to its external quoting portal. "
                "From a multi-dimensional clean core perspective, why does Subsidiary B's design produce a structurally cleaner core?"
            ),
            "options": {
                "A": "It satisfies clean core across processes (standard condition technique), data (cleansed records), integration (released OData API), and operations (no repair jobs).",
                "B": "It removes the need for SAP BTP connectivity entirely because released S/4HANA OData APIs automatically host external partner portals inside the HANA database layer.",
                "C": "It shifts contractual accountability to SAP so SAP support becomes responsible for maintaining Subsidiary B's custom pricing logic during every Feature Package Stack.",
                "D": "It avoids creating CDS view entities or Fiori Launchpad tiles, both of which SAP classifies as clean core violations inside S/4HANA Cloud Private Edition systems.",
            },
            "correct": "A",
            "explanation": (
                "Subsidiary B addresses the root causes across four clean core dimensions simultaneously—adopting standard processes, fixing data quality upstream, decoupling external consumption via released APIs, and eliminating fragile operational repair jobs. "
                "Subsidiary A's approach compounds debt across data, extensibility, and operations."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A global CIO reviewing a Private Edition transformation business case notices that the implementation partner budgeted a Clean Core Governance Board and automated compliance tooling. "
                "Procurement challenges the line item, suggesting the company can save budget now and pay for upgrade remediation only when upgrading from S/4HANA 2023 to a future release in three years. "
                "Which architectural argument best demonstrates why proactive clean core governance outperforms deferred upgrade remediation?"
            ),
            "options": {
                "A": "SAP technically blocks customers from upgrading S/4HANA Private Edition if even a single custom Z-table exists in the system, making deferred remediation impossible.",
                "B": "Unchecked legacy patterns create compounding dependencies across code and interfaces; preventing them upfront avoids exponential refactoring costs and upgrade freezes.",
                "C": "Deferred remediation affects only SAP HANA memory sizing and has no measurable impact on regression testing, interface stability, or SAP standard object adjustments.",
                "D": "Proactive clean core governance removes the need for development and quality tiers, allowing the enterprise to collapse its landscape into one production tenant.",
            },
            "correct": "B",
            "explanation": (
                "Clean core debt compounds rapidly once downstream integrations, reports, and business processes depend on non-released internal objects or standard modifications. "
                "Preventing tightly coupled extensions upfront costs a fraction of untangling them years later under upgrade pressure and keeps the ERP ready for continuous innovation."
            ),
        },
    ],
    "1.2": [
        {
            "difficulty": "Foundation",
            "question": (
                "In August 2025, SAP refined its clean core extensibility guidance (formalized in SAP Note 3578329 and the updated ABAP Extensibility Guide), evolving the well-known 3-tier extensibility model into Clean Core Levels A through D. "
                "An enterprise architect on a RISE with SAP Private Edition project is briefing leadership on why the team should report legacy IS-Oil custom code using Levels A-D instead of only Tiers 1-3. "
                "What was the primary reason SAP evolved the 3-tier model into Clean Core Levels A-D?"
            ),
            "options": {
                "A": "To retire ABAP Cloud completely and restore classic SE80 development as the sole recommended model across both Public and Private Cloud Editions of S/4HANA.",
                "B": "To merge key-user extensibility and SAP standard source code modifications into a single unrestricted tier for customers running RISE with SAP Private Edition.",
                "C": "To provide finer-grained, measurable upgrade-stability classification—separating released APIs, classic APIs, internal SAP objects, and high-risk modifications.",
                "D": "To restrict S/4HANA Private Edition customers exclusively to side-by-side SAP BTP Java development by banning all on-stack ABAP extensions across customer packages.",
            },
            "correct": "C",
            "explanation": (
                "While the 3-tier model grouped many heterogeneous legacy patterns into Tier 2 and Tier 3, Clean Core Levels A-D (SAP Note 3578329) introduce granular, objective classification based on API stability and enhancement technology. "
                "This lets Private Edition customers clearly distinguish clean ABAP Cloud extensions (A), classic API usage (B), internal object usage (C), and high-risk modifications (D) for remediation and governance reporting."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A development team builds a new on-stack extension in S/4HANA Cloud Private Edition using the ABAP for Cloud Development language version, RAP business objects, and exclusively released SAP APIs (C1/C0/C2 contracts). "
                "They also expose a released OData service to a side-by-side SAP BTP application without touching any internal or unreleased SAP objects. "
                "Under SAP's Clean Core Level A-D classification (SAP Note 3578329), how is this extension classified?"
            ),
            "options": {
                "A": "Level A — fully clean core compliant, upgrade-stable, and cloud-ready using released SAP APIs and ABAP Cloud or side-by-side SAP BTP technologies.",
                "B": "Level B — classic API compliant, because any on-stack ABAP object running inside S/4HANA Cloud Private Edition is automatically capped at Level B status.",
                "C": "Level C — conditional compliance, because RAP business objects require manual SAP changelog monitoring and re-testing during every support package upgrade.",
                "D": "Level D — non-compliant, because on-stack ABAP Cloud extensions are permitted strictly in S/4HANA Cloud Public Edition rather than Private Edition.",
            },
            "correct": "A",
            "explanation": (
                "Level A represents the highest clean core standard: extensions built with ABAP Cloud, key-user extensibility, or side-by-side on BTP that consume only released SAP APIs and released extension points. "
                "Level A extensions are guaranteed upgrade-stable and fully cloud-ready on S/4HANA Cloud Private Edition."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "While auditing an IS-Oil S/4HANA Private Edition system, the remediation lead finds a legacy custom program that contains a core modification to a standard SAP include, an implicit enhancement inside an SAP billing function module, and a direct SQL UPDATE statement writing to a standard SAP database table. "
                "Management asks how severely this object affects upgrade stability under the Clean Core Level A-D framework. "
                "Which Clean Core Level applies to these patterns, and what is the governance implication?"
            ),
            "options": {
                "A": "Level A, provided the direct table UPDATE is wrapped in a TRY/CATCH block and documented in a signed functional and technical specification document.",
                "B": "Level B, because implicit enhancements and standard SAP modifications are classified as classic SAP APIs inside S/4HANA Cloud Private Edition landscapes.",
                "C": "Level C, because SAP tracks every direct database table write in its official clean core release changelog for Private Edition customers ahead of upgrades.",
                "D": "Level D, representing non-clean-core patterns with the highest upgrade risk and data-integrity exposure that should be prioritized first for elimination.",
            },
            "correct": "D",
            "explanation": (
                "Clean Core Level D covers forbidden and highest-risk patterns such as SAP standard modifications, implicit enhancements, clones of SAP standard objects, and direct write access to SAP standard database tables. "
                "Level D objects severely threaten upgrade safety and data integrity and sit at the top of any remediation backlog."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP architect on a Private Edition project needs to create an oil-industry bulk shipment document programmatically, but checks the Cloudification Repository and confirms that no released Level A RAP BO or C1 API exists yet for that specific IS-Oil transaction. "
                "However, SAP provides a well-documented classic BAPI classified as a Classic API in the Cloudification Repository. "
                "If the architect builds a controlled classic-ABAP wrapper calling that classic BAPI and exposes it cleanly to an ABAP Cloud app, which Clean Core Level applies to the classic API usage?"
            ),
            "options": {
                "A": "Level A, because wrapping any classic BAPI inside a custom ABAP class automatically elevates the underlying SAP dependency to a released C1 contract.",
                "B": "Level B, representing established classic SAP APIs (classified BAPIs and classic BAdIs) offering a controlled, lower-risk fallback in Private Edition.",
                "C": "Level D, because invoking any classic BAPI function module is classified identically in upgrade risk to modifying SAP standard source code directly.",
                "D": "Level C, because every SAP function module—whether a documented classic BAPI or an internal routine—is unconditionally classified as an internal object.",
            },
            "correct": "B",
            "explanation": (
                "Clean Core Level B covers classic SAP APIs—such as classic BAPIs, classic BAdIs, and documented classic interfaces designated as Level B in the Cloudification Repository. "
                "In Private Edition, Level B is an accepted, upgrade-resilient fallback when no Level A released API exists, and isolating it in a clean wrapper makes future migration to Level A straightforward."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "During custom code classification of 2,500 legacy ECC objects for a RISE governance dashboard, an analyst notices a large group of custom reports that execute SELECT queries directly on unreleased internal SAP tables and call undocumented internal SAP function modules, without modifying SAP code or writing to SAP tables. "
                "How are these internal, non-released SAP object dependencies categorized under Clean Core Levels A-D?"
            ),
            "options": {
                "A": "Level A, because read-only SELECT statements against internal tables never corrupt standard SAP database records during transactional processing.",
                "B": "Level B, because any SAP database table or function module that existed in ECC 6.0 is automatically grandfathered into Classic API status on RISE.",
                "C": "Level C, representing usage of internal SAP objects without API stability guarantees that require changelog tracking and upgrade impact assessment.",
                "D": "Level D, because every read-only SELECT query targeting a standard SAP table is classified identically to a core source code modification.",
            },
            "correct": "C",
            "explanation": (
                "Level C captures custom code that relies on internal (unreleased, non-classic-API) SAP objects and conditional technologies. "
                "Because internal SAP objects can change across upgrades without API stability guarantees, Level C extensions carry elevated upgrade maintenance risk and must be monitored via changelogs and targeted for modernization."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An enterprise architect is explaining to a long-time SAP customer how their existing Tier 1 / Tier 2 / Tier 3 governance slides map onto the newer Clean Core Levels A-D model. "
                "Specifically, the customer had previously placed both classic BAPI wrappers and unreleased internal SAP function calls together under 'Tier 2' and 'Tier 3', making executive risk reporting blurry. "
                "How does the Level A-D concept improve upon the earlier 3-tier extensibility model?"
            ),
            "options": {
                "A": "It maps Tier 1 broadly to Level A while splitting the coarse Tier 2/3 space into Levels B (classic APIs), C (internal objects), and D (high-risk violations).",
                "B": "It removes Tier 1 completely and elevates all Tier 3 legacy ABAP objects to Level A compliance for customers under RISE with SAP Private Edition contracts.",
                "C": "It replaces automated ABAP Test Cockpit static analysis checks with manual quarterly questionnaire scoring completed by functional project leads.",
                "D": "It applies Levels A and B exclusively to side-by-side SAP BTP applications while assigning Levels C and D strictly to classic SAP GUI Dynpro screens.",
            },
            "correct": "A",
            "explanation": (
                "The older 3-tier model conflated very different risk profiles inside Tier 2 and Tier 3. "
                "Levels A-D refine this by mapping cloud-ready released API extensions to Level A while cleanly separating classic APIs (Level B), internal SAP object dependencies (Level C), and severe violations like modifications and direct table writes (Level D)."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A lead developer creates an ABAP Cloud (Language Version 5) RAP application (Level A), but to work around a missing released API, adds a classic ABAP wrapper class in a separate software component that calls an unreleased internal SAP function module (Level C). "
                "During the architecture review board, the developer claims the overall extension should be reported as Level A because 90% of the lines of code are written in ABAP Cloud. "
                "How should the Clean Core governance board classify the overall extension's clean core level?"
            ),
            "options": {
                "A": "Level A, because over 90% of the custom lines of code compile cleanly under the ABAP for Cloud Development language version inside Eclipse ADT.",
                "B": "Level B, by averaging the Level A RAP frontend and the Level C internal function call into a blended intermediate clean core governance rating.",
                "C": "Level D, because combining two ABAP language versions inside separate packages of the same S/4HANA Private Edition system is automatically a Level D breach.",
                "D": "Level C, because an extension's effective level is governed by its weakest SAP dependency, even though isolating it in a thin wrapper eases future replacement.",
            },
            "correct": "D",
            "explanation": (
                "In clean core governance, an extension's upgrade stability is governed by its weakest underlying dependency (the 'lowest common denominator' principle). "
                "Calling an internal SAP object pulls the dependency profile to Level C, even though wrapping it cleanly isolates the blast radius so the team can swap in a Level A API once SAP releases one."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An SAP S/4HANA Cloud Private Edition customer is defining target KPIs for its multi-year clean core roadmap with SAP MaxAttention. "
                "The programme director asks whether Level B extensions are considered 'clean core' or if they must be banned entirely alongside Level D modifications. "
                "Based on SAP's August 2025 clean core level guidance, how should the architect position Level B?"
            ),
            "options": {
                "A": "Level B is treated identically to Level D and voids SAP standard product maintenance support under a RISE with SAP Private Edition contract.",
                "B": "Level A is preferred for all new build, while Level B (classic APIs) is an accepted clean-core-compliant fallback in Private Edition when no Level A API exists.",
                "C": "Level B is mandatory for all new S/4HANA Private Edition developments, and Level A should be avoided until migrating to S/4HANA Cloud Public Edition.",
                "D": "Level B applies exclusively to SAP ICC-certified partner add-ons installed via SAINT and cannot be used by customer development teams in Z-packages.",
            },
            "correct": "B",
            "explanation": (
                "SAP's clean core level framework considers both Level A (strictly cloud-ready) and Level B (classic APIs) within the clean core zone for Private Edition, with Level A strongly preferred whenever available. "
                "Level C is conditional/non-clean-core debt to be reduced over time, and Level D represents severe violations to be eliminated."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A functional consultant proposes cloning a 4,000-line standard SAP IS-Oil pricing report into a `Z_` program so the team can alter three calculation lines without triggering an SSCR modification key. "
                "The consultant argues that cloning is clean core compliant because no SAP standard object is directly modified. "
                "How does the Clean Core Level A-D model evaluate cloning SAP standard code?"
            ),
            "options": {
                "A": "Cloning SAP standard programs is Level D because cloned code freezes internal dependencies, forfeits SAP fixes and legal updates, and causes upgrade drift.",
                "B": "Cloning SAP standard programs is classified as Level A as long as the cloned report resides inside the customer Z or Y development namespace.",
                "C": "Cloning SAP standard programs is classified as Level B because avoiding an SSCR modification key keeps transaction SE95 clean during upgrades.",
                "D": "Cloning SAP standard programs is automatically converted by the ABAP Cloud compiler into a released RAP business object during major release upgrades.",
            },
            "correct": "A",
            "explanation": (
                "Cloning SAP standard code is an anti-pattern classified at Level D under SAP's clean core guidelines. "
                "Although it avoids an SSCR modification key, it copies internal SAP logic and dependencies, misses future SAP security/functional fixes, and breaks unpredictably during upgrades."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An energy company has 3,200 custom objects migrating to S/4HANA Cloud Private Edition: 450 are Level A, 850 are Level B, 1,450 are Level C, and 450 are Level D. "
                "Budget constraints allow remediating only 600 objects during the initial conversion wave, with remaining remediation planned across three post-go-live releases. "
                "Which remediation prioritization strategy best aligns with the Clean Core Level A-D risk model?"
            ),
            "options": {
                "A": "Convert all 850 Level B classic API objects to Level A first while deferring Level D core modifications and direct table writes to year three.",
                "B": "Rewrite all 1,450 Level C reports in Python on SAP BTP immediately while keeping Level D modifications untouched so existing ECC screens look unchanged.",
                "C": "Freeze all remediation until SAP releases Level A equivalents for 100% of IS-Oil transactions, since moving from Level D to Level B offers zero benefit.",
                "D": "Eliminate the 450 Level D objects first and retire unused Level C code via SUSG/SCMON usage data, keeping stable Level B objects for later waves.",
            },
            "correct": "D",
            "explanation": (
                "Remediation should target the highest upgrade risk first: eliminating Level D violations (modifications, implicit enhancements, direct writes) and decommissioning dead custom code via SUSG/SCMON usage analysis. "
                "Moving a high-risk Level D modification to a Level A or even a controlled Level B classic API yields immediate upgrade stability gains."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "During an architecture board review, a developer presents an enhancement implemented using a classic customer exit (SMOD/CMOD) that invokes an unreleased internal SAP subroutine (`PERFORM ... IN PROGRAM`). "
                "The developer notes that SAP Note 3578329 distinguishes between the enhancement technology used and the APIs consumed. "
                "How do these two dimensions interact when evaluating clean core level compliance?"
            ),
            "options": {
                "A": "Clean core evaluation inspects only the enhancement technology; once an enhancement spot is allowed, any internal subroutine call inside it is ignored.",
                "B": "Clean core evaluation inspects only API usage; implicit enhancements are permitted at Level A provided every statement inside them calls released C1 classes.",
                "C": "Clean core evaluation assesses both allowed enhancement technology and consumed SAP APIs; a disallowed hook or internal routine call lowers the clean core level.",
                "D": "Classic SMOD/CMOD customer exits automatically elevate any `PERFORM ... IN PROGRAM` call to Level B compatibility when executed on S/4HANA 2023 or higher.",
            },
            "correct": "C",
            "explanation": (
                "SAP's clean core check model (SAP Note 3578329 and corresponding ATC clean core checks) evaluates both the enhancement technology (e.g., released BAdI vs classic exit vs implicit enhancement) and the APIs/objects called inside the implementation. "
                "Both dimensions must comply for an extension to achieve Level A or Level B status."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A client's internal audit team asks how the RISE implementation team will prove clean core progress to the CIO every quarter without relying on manually maintained Excel spreadsheets. "
                "The client runs S/4HANA Cloud Private Edition 2023 and wants automated classification aligned with Levels A-D. "
                "Which architectural approach delivers objective, repeatable Clean Core Level A-D governance reporting?"
            ),
            "options": {
                "A": "Export transaction SE80 package trees into Microsoft Excel each quarter and ask each developer to self-certify their own objects as Level A or Level B.",
                "B": "Run ABAP Test Cockpit (ATC) using Cloudification Repository Clean Core checks (Usage of APIs and Allowed Enhancement Technologies) to track Levels A-D.",
                "C": "Count the total number of CTS transport requests released per quarter, assuming fewer transports automatically reflect higher Level A clean core compliance.",
                "D": "Disable classic ABAP syntax warnings in transaction SE38 so only fatal compiler failures appear in executive clean core governance scorecards.",
            },
            "correct": "B",
            "explanation": (
                "SAP publishes machine-readable API and enhancement classifications in the Cloudification Repository that power ATC clean core checks. "
                "Running these checks centrally provides auditable, repeatable Level A-D KPIs and detects regressions before non-compliant code reaches production."
            ),
        },
    ],
    "1.3": [
        {
            "difficulty": "Foundation",
            "question": (
                "A finance manager on an S/4HANA Cloud Private Edition project requests adding two custom tracking attributes—'Regulatory Permit Number' and 'Joint Venture Cost Pool'—to the standard Purchase Order header, making them visible on the Fiori Manage Purchase Orders app, searchable in analytical CDS views, and included in standard OData APIs. "
                "No complex multi-table orchestration or external partner portal is required. "
                "Which clean core extensibility option is the best first choice for this requirement?"
            ),
            "options": {
                "A": "Build a side-by-side CAP application on SAP BTP Cloud Foundry that replicates the entire Purchase Order header table into SAP HANA Cloud.",
                "B": "Use Key User In-App Extensibility (Custom Fields app) to add the fields across UI, CDS data sources, and released APIs cleanly at Level A.",
                "C": "Modify the standard EKKO database table directly in SE11 using an SSCR core modification key and patch the standard Fiori JavaScript controller.",
                "D": "Create a custom ABAP module pool screen in SE80 that writes the two fields to a standalone Z-table decoupled from standard Purchase Order screens.",
            },
            "correct": "B",
            "explanation": (
                "Key User Extensibility (specifically the Custom Fields Fiori app) is designed for adding fields to SAP business contexts and automatically propagating them across UIs, forms, CDS views, and released APIs. "
                "It requires minimal effort, stays strictly at Clean Core Level A, and avoids unnecessary custom code or side-by-side duplication."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A downstream fuels distributor wants to build a high-traffic external portal where 4,000 independent gas station dealers log in with non-SAP identities, view promotional offers, upload compliance certificates, and submit bulk replenishment orders that subsequently trigger S/4HANA sales order creation. "
                "The portal must scale independently during seasonal campaigns and remain available even during planned S/4HANA Private Edition maintenance windows. "
                "Which extensibility option best fits this requirement?"
            ),
            "options": {
                "A": "Key User In-App Extensibility using Custom Business Objects and UI Adaptation hosted directly inside S/4HANA Cloud Private Edition.",
                "B": "Developer On-Stack Extensibility using classic ABAP Dynpro screens exposed directly to external dealer browsers over the public internet.",
                "C": "Side-by-Side Extensibility on SAP BTP (e.g., CAP or SAP Build with Work Zone), integrating asynchronously or via released OData/Event APIs.",
                "D": "Direct database replication using native HANA SQL links from an external web server straight into S/4HANA standard sales order tables.",
            },
            "correct": "C",
            "explanation": (
                "Side-by-side extensibility on SAP BTP is ideal for loosely coupled external-facing apps, independent scaling, resilience during ERP maintenance, and non-ERP user populations (such as external dealers). "
                "Integrating via released APIs and events keeps S/4HANA core clean and secure."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An oil refining business needs a complex custom production-yield reconciliation application that reads millions of rows from S/4HANA Universal Journal (`I_JournalEntryItem`), Material Documents, and Plant Maintenance orders in real time, runs complex ABAP calculations, and commits adjustments inside the same transactional LUW as S/4HANA posting logic. "
                "Key user tools cannot express the multi-entity transactional logic, and replicating millions of financial rows to BTP for real-time synchronous locking would introduce unacceptable latency and data-consistency risk. "
                "Which clean core extensibility option is most appropriate?"
            ),
            "options": {
                "A": "Developer On-Stack Extensibility (ABAP Cloud / embedded Steampunk inside S/4HANA Private Edition) using RAP and released CDS views and APIs.",
                "B": "Key User In-App Extensibility using only UI Adaptation Mode and saved filter variants inside the standard SAP Fiori Launchpad.",
                "C": "Side-by-Side Extensibility on SAP BTP relying on nightly CSV file exports over SFTP to reconcile financial postings offline in batch mode.",
                "D": "Classic core modifications directly inside the SAP Universal Journal posting include using SE38 repair mode and an SSCR registration key.",
            },
            "correct": "A",
            "explanation": (
                "On-stack Developer Extensibility (ABAP Cloud / embedded Steampunk) is designed precisely for tightly coupled extensions requiring direct, high-volume SQL access to S/4HANA data via released CDS views and transactional proximity to core LUWs. "
                "It delivers full ABAP/RAP power while remaining upgrade-safe at Clean Core Level A."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "During an architecture training session, a junior consultant asks how the three clean core extensibility styles—Key User, On-Stack Developer (ABAP Cloud), and Side-by-Side on SAP BTP—differ in terms of target persona and primary tooling. "
                "Which comparison accurately summarizes the three extensibility options?"
            ),
            "options": {
                "A": "Key User uses ADT in Eclipse; On-Stack Developer uses SAP Build Code; Side-by-Side uses in-app Fiori Custom Fields inside S/4HANA.",
                "B": "Key User uses classic transaction SE80; On-Stack Developer uses BTP Cloud Foundry; Side-by-Side uses SAP GUI customer exit transaction CMOD.",
                "C": "All three extensibility styles use SAP Business Application Studio exclusively and require provisioning standalone SAP HANA Cloud instances.",
                "D": "Key User uses in-app Fiori no/low-code tools; On-Stack Developer uses ABAP Cloud/RAP in ADT inside S/4HANA; Side-by-Side uses BTP runtimes.",
            },
            "correct": "D",
            "explanation": (
                "Key User Extensibility empowers functional experts via browser-based Fiori tools (Custom Fields, Custom Logic, UI Adaptation, Custom Business Objects). "
                "On-Stack Developer Extensibility uses ABAP Cloud and RAP in Eclipse ADT directly inside S/4HANA, while Side-by-Side Extensibility uses SAP BTP runtimes for decoupled, multi-system, or external-facing solutions."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A functional consultant wants to add a simple validation rule checking that a custom 'Safety Inspection Date' field is populated whenever a Purchase Order exceeds USD 50,000, using a released SAP BAdI available in the Custom Logic Fiori app. "
                "An ABAP developer suggests instead spinning up a BTP subaccount with a CAP microservice and an Event Mesh listener to perform the check asynchronously after the PO is saved. "
                "Why is the Key User Custom Logic option superior to the side-by-side proposal here?"
            ),
            "options": {
                "A": "Side-by-side CAP applications on Cloud Foundry are technically blocked from calling any released OData APIs exposed by S/4HANA Cloud Private Edition.",
                "B": "Key User Custom Logic allows functional consultants to execute direct SQL UPDATE statements on EKKO, whereas side-by-side CAP services cannot.",
                "C": "SAP Event Mesh and Advanced Event Mesh cannot be licensed or connected together with a RISE with SAP S/4HANA Cloud Private Edition landscape.",
                "D": "Synchronous pre-save validation belongs inside the ERP save sequence; a released BAdI in Custom Logic blocks invalid POs immediately at Level A.",
            },
            "correct": "D",
            "explanation": (
                "Blocking an invalid document before commit requires synchronous, in-process execution inside the S/4HANA transactional sequence. "
                "Using a released BAdI via Key User Custom Logic (or On-Stack ABAP Cloud if logic is complex) fulfills the requirement cleanly at Level A without introducing asynchronous race conditions or unnecessary BTP infrastructure."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An organization is moving from S/4HANA Cloud Public Edition workshops to designing its actual S/4HANA Cloud Private Edition landscape (release 2023). "
                "The lead architect reminds the team of the special considerations for Private Edition covered in SAP's Clean Core Extensibility guidance. "
                "Which architectural capability is uniquely available in S/4HANA Cloud Private Edition compared to Public Cloud Edition when addressing a business requirement with no released Level A API?"
            ),
            "options": {
                "A": "Private Edition allows controlled classic-ABAP wrappers around classified Level B classic APIs (like BAPIs) exposed to ABAP Cloud, unlike Public Cloud.",
                "B": "Private Edition automatically converts every side-by-side Node.js CAP application on BTP into an on-stack ABAP Cloud class during MTA deployment.",
                "C": "Private Edition disables Key User In-App Extensibility Fiori apps completely because only full developer extensibility is supported under RISE.",
                "D": "Private Edition requires every custom database table to reside in SAP BTP HANA Cloud rather than inside the S/4HANA Private Edition schema.",
            },
            "correct": "A",
            "explanation": (
                "Unlike Public Cloud Edition where classic ABAP is prohibited, S/4HANA Cloud Private Edition supports coexistence of ABAP Cloud and classic ABAP. "
                "When a required released Level A API does not yet exist (common in industry solutions like IS-Oil), Private Edition allows wrapping a Level B classic API in a controlled adapter so the main extension still runs in ABAP Cloud."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A logistics lead wants to build a custom hub application that combines shipment schedules from S/4HANA Private Edition, carrier telemetry from a third-party IoT cloud, weather alerts from an external REST service, and approval workflows involving non-SAP external contractors. "
                "The ABAP team offers to build it on-stack inside S/4HANA using ABAP Cloud because they already know ABAP well. "
                "Why should the enterprise architect steer this use case toward Side-by-Side Extensibility on SAP BTP instead of on-stack development?"
            ),
            "options": {
                "A": "On-stack ABAP Cloud inside S/4HANA Private Edition does not support Fiori elements user interfaces, OData V4 service bindings, or HTTP outbound calls.",
                "B": "Multi-system orchestration with third-party cloud feeds, external contractor access, and independent lifecycles belongs decoupled on SAP BTP, not in the ERP core.",
                "C": "On-stack ABAP Cloud is prevented from reading standard S/4HANA shipment CDS views due to strict database schema isolation between custom and SAP packages.",
                "D": "SAP RISE subscription licensing restricts Private Edition customers to at most ten custom RAP business objects inside a single production tenant.",
            },
            "correct": "B",
            "explanation": (
                "When an application primarily orchestrates multiple external systems, serves non-ERP users, and has an independent lifecycle and scaling profile, side-by-side extensibility on SAP BTP is the right architectural home. "
                "Even if the team prefers ABAP skills, SAP BTP ABAP Environment (Steampunk) offers a side-by-side ABAP option without overloading the S/4HANA core."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A business analyst has already created a Custom Business Object (CBO) using Key User Extensibility to track small safety checklists, and now wants to expand it into a full-scale multi-level transactional engine with complex draft handling, custom lock objects, background application jobs, and integration with five external services. "
                "The technical architect warns that the requirement has outgrown Key User Extensibility. "
                "What is the key architectural boundary between Key User Extensibility and Developer Extensibility?"
            ),
            "options": {
                "A": "Key User Extensibility is classified as Clean Core Level C, whereas Developer Extensibility is the sole mechanism that achieves Clean Core Level A.",
                "B": "Key User Extensibility cannot be transported from Development to Production, whereas Developer Extensibility supports CTS transport requests across tiers.",
                "C": "Key User targets lightweight in-app extensions (fields, simple BAdIs/CBOs, UI tweaks), whereas Developer Extensibility adds ADT, complex RAP BOs, and ABAP Unit.",
                "D": "Key User Extensibility works exclusively inside classic SAP GUI transactions, whereas Developer Extensibility works exclusively on mobile Fiori browsers.",
            },
            "correct": "C",
            "explanation": (
                "Key User Extensibility intentionally restricts complexity (e.g., limited ABAP subset in Custom Logic, simple structures in CBOs, no full ABAP Unit/ADT refactoring) to keep it safe for functional users. "
                "Once a solution demands complex transactional orchestration, deep CDS modeling, custom jobs, or automated testing, it should be built with Developer Extensibility (on-stack ABAP Cloud or side-by-side on BTP)."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An enterprise with a strong ABAP engineering team needs a decoupled side-by-side extension on SAP BTP to consolidate invoice approvals across two S/4HANA Private Edition systems and one legacy ERP. "
                "Management is concerned that adopting Node.js or Java CAP will require hiring a brand-new engineering team before go-live. "
                "How does SAP's extensibility portfolio address side-by-side development for ABAP-skilled teams?"
            ),
            "options": {
                "A": "Side-by-side extensions on SAP BTP can only be written in Node.js or Java; ABAP is strictly confined to on-stack S/4HANA Private Edition extensions.",
                "B": "The team must build the multi-ERP consolidation hub inside one of the S/4HANA Private Edition production cores using classic synchronous RFC calls.",
                "C": "SAP BTP ABAP Environment ('Steampunk') lets teams build decoupled side-by-side ABAP Cloud/RAP apps on BTP connected via Cloud Connector and released APIs.",
                "D": "SAP Build Process Automation requires writing classic ABAP function modules directly inside the SAP BTP Cloud Foundry container runtime.",
            },
            "correct": "C",
            "explanation": (
                "Side-by-side extensibility on SAP BTP is not restricted to CAP (Node.js/Java). "
                "SAP BTP ABAP Environment lets ABAP-proficient organizations build clean, decoupled side-by-side RAP applications using their existing ABAP Cloud skills while keeping ERP cores cleanly separated."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A global energy company is evaluating a new RICEFW request: a real-time hydrocarbon mass-balance calculation that runs during goods movement posting (tightly coupled to S/4HANA inventory quantities), plus a sleek partner dashboard allowing joint-venture auditors outside the company to review monthly mass-balance certificates and raise disputes. "
                "The project manager insists on picking exactly one extensibility style for the entire initiative to simplify architecture. "
                "What hybrid clean core architecture should the enterprise architect recommend?"
            ),
            "options": {
                "A": "Implement both the core posting calculation and the external auditor portal inside Key User Custom Business Objects so everything runs in one browser tool.",
                "B": "Run the tightly coupled posting calculation on-stack in ABAP Cloud/RAP and expose OData/Event APIs to a decoupled side-by-side BTP app for external auditors.",
                "C": "Move the real-time goods-movement inventory lock into a CAP microservice on BTP and expose classic SAP GUI over VPN to external joint-venture auditors.",
                "D": "Build a single classic ABAP Web Dynpro application inside S/4HANA Private Edition and grant external auditors direct SAP GUI dialog accounts via Citrix.",
            },
            "correct": "B",
            "explanation": (
                "Complex enterprise requirements frequently span multiple extension patterns and benefit from a deliberate hybrid architecture. "
                "Keeping tightly coupled transactional calculations on-stack while decoupling the external partner UX and dispute workflow onto SAP BTP via released APIs maximizes both ERP performance and cloud agility."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An S/4HANA Cloud Private Edition customer is upgrading from S/4HANA 2020 to S/4HANA 2023 and wants to begin on-stack Developer Extensibility (ABAP Cloud) immediately before the upgrade completes. "
                "The Basis lead flags a release-level prerequisite from SAP's Private Edition extensibility documentation. "
                "Why is the target S/4HANA release version critical for enabling full on-stack ABAP Cloud (embedded Steampunk) extensibility?"
            ),
            "options": {
                "A": "Full on-stack ABAP Cloud (embedded Steampunk, Language Version 5, and released local APIs) became available in S/4HANA Private Edition from release 2022.",
                "B": "On-stack ABAP Cloud was deprecated starting in S/4HANA 2022 and is supported exclusively on legacy S/4HANA 2020 and earlier on-premise releases.",
                "C": "S/4HANA 2023 removes support for Eclipse ADT connections, forcing all on-stack ABAP Cloud development to move back into SAP GUI transaction SE80.",
                "D": "Key User Custom Fields and Custom Logic apps require S/4HANA 2023 and did not exist in earlier S/4HANA 2020 or 2021 Private Edition releases.",
            },
            "correct": "A",
            "explanation": (
                "Full on-stack ABAP Cloud developer extensibility ('embedded Steampunk', ABAP for Cloud Development language version, and expanding C1 released local APIs) was introduced in S/4HANA 2022 (and expanded significantly in 2023+). "
                "Upgrading from 2020 to 2023 is therefore a foundational enabler for Level A on-stack development in Private Edition."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An architecture board is establishing a decision rubric for every RICEFW item that survives Fit-to-Standard analysis on a RISE with SAP Private Edition programme. "
                "The team wants a consistent order of preference that balances TCO, upgrade safety, and technical fit. "
                "Which decision sequence best reflects SAP's clean core extensibility best practices?"
            ),
            "options": {
                "A": "Classic ABAP in SE80 first, then Side-by-side BTP apps, then Key User Extensibility tools, and finally standard S/4HANA configuration when budgets allow.",
                "B": "Side-by-side CAP on BTP for every requirement first, then core modifications when APIs lag, and Key User Extensibility only if BTP quota runs out.",
                "C": "Clone standard SAP reports first, wrap those clones in custom OData V2 services, deploy them on BTP Cloud Foundry, and skip Fit-to-Standard workshops.",
                "D": "Standard configuration first, then Key User for simple gaps, then On-Stack ABAP Cloud (tight coupling) or Side-by-Side BTP (decoupled), then Level B wrappers.",
            },
            "correct": "D",
            "explanation": (
                "SAP's clean core decision hierarchy starts with standard configuration, moves to low-effort Key User Extensibility for straightforward in-app adjustments, chooses between On-Stack ABAP Cloud (tight coupling) and Side-by-Side BTP (loose coupling/external/multi-system) for full custom apps, and falls back to controlled Level B wrappers in Private Edition only when a released Level A API is unavailable."
            ),
        },
    ],
    "1.4": [
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP developer migrating legacy custom code onto S/4HANA Cloud Private Edition 2023 discovers dozens of direct SELECT queries against classic tables like MARA, VBAK, and TVARVC, plus calls to classic function modules. "
                "The developer wants a fast, authoritative way to verify whether each SAP object is released for ABAP Cloud or what its released successor object is. "
                "Which official SAP tool and GitHub repository provide this exact lookup and also supply the metadata behind ATC clean core checks?"
            ),
            "options": {
                "A": "SAP Software Download Center (launchpad.support.sap.com) using manual PDF release note searches across every support package archive.",
                "B": "SAP GUI transaction SE16N filtering table TADIR by standard SAP software component name and checking the object creation timestamp.",
                "C": "SAP BTP Cockpit Entitlements dashboard inside the global account service marketplace showing subaccount quota assignments.",
                "D": "The SAP Cloudification Repository (`SAP/abap-atc-cr-cv-s4hc`) and its interactive web-based Cloudification Repository Viewer.",
            },
            "correct": "D",
            "explanation": (
                "SAP maintains the Cloudification Repository (`SAP/abap-atc-cr-cv-s4hc` on GitHub) and the interactive Cloudification Repository Viewer specifically to publish released-object lists, recommended successors, and clean core API classifications. "
                "The exact same repository JSON files also feed SAP's ABAP Test Cockpit (ATC) cloud-readiness and clean core checks."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A developer working on an S/4HANA Cloud Private Edition project opens the Cloudification Repository Viewer to check whether CDS view `I_SalesOrder` and a classic BAPI are available on their Private Edition system. "
                "By default, the viewer loads the Public Cloud view (`objectReleaseInfo_Latest`), which flags several Private Edition objects differently than what exists on the customer's system. "
                "Which view in the Cloudification Repository Viewer should a Private Edition developer specifically select?"
            ),
            "options": {
                "A": "The Public Cloud default view (`objectReleaseInfo_Latest`), because Public and Private Editions ship identical released object catalogs on every release.",
                "B": "The `objectReleaseInfo_PCELatest` (SAP Cloud ERP Private) view, plus the Classic API clean core classifications view when checking Level B options.",
                "C": "The SAP BTP Neo Environment legacy view, because S/4HANA Cloud Private Edition inherits its released API catalog directly from Neo.",
                "D": "The SAP ECC 6.0 EHP8 compatibility view, because S/4HANA Cloud Private Edition automatically exposes all classic ECC tables as Level A.",
            },
            "correct": "B",
            "explanation": (
                "For S/4HANA Cloud Private Edition, developers must select the `objectReleaseInfo_PCELatest` (SAP Cloud ERP Private) view rather than the Public Cloud default, because Private Edition follows its own release cycle and API scope. "
                "Additionally, the Classic API clean core classifications view identifies Level B classic APIs usable in Private Edition."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "In Eclipse ADT and the Cloudification Repository Viewer, an ABAP developer sees release contracts labeled `C0`, `C1`, and `C2` next to SAP standard objects. "
                "The developer wants to read data from an SAP CDS view inside an on-stack ABAP Cloud class and also expose a custom extension field on an SAP RAP BO. "
                "Which release contract correctly matches system-internal consumption versus extension versus remote API usage?"
            ),
            "options": {
                "A": "`C1` is Use System-Internally (ABAP Cloud/Key User), `C0` is Extend (released extension point), and `C2` is Use as Remote API (external/BTP).",
                "B": "`C0` denotes a classic Level D core modification, `C1` denotes a remote SOAP API only, and `C2` denotes an unreleased internal SAP table.",
                "C": "`C1` is restricted exclusively to SAP BTP CAP Node.js apps, while `C2` is restricted exclusively to classic SAP GUI ALV grid reports.",
                "D": "`C0`, `C1`, and `C2` indicate the three severity levels of ABAP Test Cockpit findings (Priority 1 Error, Priority 2 Warning, Priority 3 Info).",
            },
            "correct": "A",
            "explanation": (
                "SAP's API release contracts define explicit stability guarantees: `C1` allows system-internal consumption in ABAP Cloud (and/or Key User), `C0` allows extending the object (e.g., CDS/RAP extensibility), and `C2` permits remote API consumption from external or side-by-side systems."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP developer is remediating a custom pricing utility that reads configuration switches from table `TVARVC` and generates sequential IDs using function module `NUMBER_GET_NEXT`. "
                "Both objects trigger clean core violations in ABAP Cloud. "
                "When the developer looks up these classic objects in the Cloudification Repository Viewer, what critical information does the viewer provide beyond simply stating 'not released'?"
            ),
            "options": {
                "A": "It automatically rewrites the custom ABAP source code in Eclipse and imports an approved transport into production without developer review.",
                "B": "It unlocks the standard SAP dictionary object in transaction SE11 so the developer can manually switch its release contract to `C1`.",
                "C": "It shows the object's state (`notToBeReleased` or `classicAPI`) and points to SAP's released successor objects or concepts (e.g., `CL_NUMBERRANGE_RUNTIME`).",
                "D": "It issues a permanent system-wide ATC exemption certificate for every custom program referencing `TVARVC` or `NUMBER_GET_NEXT`.",
            },
            "correct": "C",
            "explanation": (
                "The Cloudification Repository Viewer not only shows whether an object is released, deprecated, or `notToBeReleased`, it also lists official successor objects (and successor concepts/notes) so developers can rapidly identify the clean-core replacement."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An ABAP team on S/4HANA Cloud Private Edition 2023 wants to know how the Cloudification Repository distinguishes between Level A released APIs and Level B classic APIs introduced in SAP's August 2025 Clean Core Check framework. "
                "While reviewing the `SAP/abap-atc-cr-cv-s4hc` repository, they find separate JSON files and viewer tabs for released objects versus classic APIs. "
                "What does an object's presence in the Classic API clean core classification list signify for a Private Edition developer?"
            ),
            "options": {
                "A": "The object can be invoked directly from ABAP for Cloud Development (Language Version 5) without any wrapper class or activation syntax error.",
                "B": "The object is a stable Level B classic SAP interface usable inside a governed classic-ABAP wrapper when no Level A released API exists yet.",
                "C": "The object is scheduled for immediate deletion in the next Feature Package Stack and is therefore classified as a Level D core violation.",
                "D": "The object is available exclusively on SAP BTP ABAP Environment ('Steampunk') and does not exist inside S/4HANA Cloud Private Edition.",
            },
            "correct": "B",
            "explanation": (
                "Classic APIs (Level B) do not carry a C1 ABAP Cloud release contract, so ABAP for Cloud Development blocks direct calls to them. "
                "However, because SAP classifies them as Level B in the Cloudification Repository, Private Edition teams can call them inside a thin classic-ABAP wrapper class (which itself gets released for ABAP Cloud) without dropping to Level C or D."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A developer searches the Cloudification Repository Viewer for standard table `MARA` (General Material Data) while building a new ABAP Cloud material lookup service. "
                "The viewer marks `MARA` as `notToBeReleased` and lists a released successor CDS view such as `I_Product`. "
                "Why does SAP intentionally mark core database tables like `MARA` as `notToBeReleased` rather than releasing the raw tables directly?"
            ),
            "options": {
                "A": "Because the SAP HANA database engine does not support Open SQL SELECT statements against physical tables when called from ABAP Cloud classes.",
                "B": "Because `MARA` was removed completely from S/4HANA Cloud Private Edition and no longer exists anywhere in the underlying HANA database schema.",
                "C": "Because CDS view entities bypass all SAP authorization checks automatically, making them faster to configure than raw transparent table reads.",
                "D": "Because raw tables couple code to internal schemas, whereas released `I_*` CDS views offer a stable, semantically rich, authorization-checked layer.",
            },
            "correct": "D",
            "explanation": (
                "Direct table dependencies couple custom code to SAP's internal persistence schema and bypass standardized DCL access controls and semantic conversions. "
                "Releasing stable `I_*` CDS view entities instead lets SAP refactor underlying database tables safely across upgrades while keeping custom extensions intact."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A senior developer is reviewing an SAP object in Eclipse ADT and notices the API State tab in the Properties view shows 'Not Released', even though the Cloudification Repository Viewer on GitHub Pages lists it as `released` in `objectReleaseInfo_PCELatest`. "
                "The customer's S/4HANA Cloud Private Edition system is running S/4HANA 2022 FPS01, whereas `PCELatest` reflects the newest Private Edition release. "
                "What caused this discrepancy, and how should the developer handle it?"
            ),
            "options": {
                "A": "Eclipse ADT has a metadata caching bug; the developer should ignore ADT and force-activate because GitHub Pages overrides the ABAP compiler.",
                "B": "The Cloudification Repository Viewer tracks SAP BTP Kyma microservices only and should never be compared against local Eclipse ADT API States.",
                "C": "The object was released in a newer Private Edition release than 2022 FPS01; match the viewer/JSON to the target release and verify API State in ADT.",
                "D": "The developer should manually update SAP standard table `ARS_API_STATE` in S/4HANA 2022 FPS01 to flip the object's contract status to `C1` released.",
            },
            "correct": "C",
            "explanation": (
                "`PCELatest` reflects the latest S/4HANA Cloud Private Edition release, which contains newly released APIs not yet released in older versions like 2022 FPS01. "
                "Developers must always match the Cloudification Repository version to their target release and confirm local API state in ADT—never manipulate SAP's internal API state tables."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An ABAP team notices that the `SAP/abap-atc-cr-cv-s4hc` repository README highlights a major update available since August 2025: a dedicated 'Clean Core Check' complementing the classic 'Cloud Readiness' check for Cloud ERP Private. "
                "What two core check areas does this Clean Core Check combine using the Cloudification Repository data?"
            ),
            "options": {
                "A": "Usage of APIs (classifying consumed SAP objects across Levels A-D) and Allowed Enhancement Technologies (checking how code hooks into SAP).",
                "B": "SAP HANA database memory compression ratios and Fiori Launchpad custom CSS theme compatibility across mobile and desktop browsers.",
                "C": "SAP Cloud Connector TLS certificate expiration dates and SAP Cloud Identity Services (IAS) SAML token provisioning latency.",
                "D": "ABAP source code line-length formatting standards and classic SAP GUI screen resolution checks across Dynpro transactions.",
            },
            "correct": "A",
            "explanation": (
                "As documented in the Cloudification Repository README (and SAP Note 3565942), the Clean Core Check for SAP Cloud ERP Private evaluates two foundational pillars: 'Usage of APIs' and 'Allowed Enhancement Technologies'. "
                "Together they map custom code objectively to Clean Core Levels A-D."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "During an IS-Oil remediation workshop, a developer searches the Cloudification Repository Viewer for a classic function module and finds its state listed as `noAPI` (or `notToBeReleased` with no listed successor). "
                "The business requirement is mandatory for legal excise duty reporting in Private Edition. "
                "What is the recommended clean core engineering response when no released Level A successor exists yet?"
            ),
            "options": {
                "A": "Abandon the statutory legal reporting requirement because S/4HANA Cloud Private Edition forbids any custom code lacking a C1 released successor.",
                "B": "Modify the standard SAP function module to strip out its internal dependencies and save the modified copy inside package `$TMP` in production.",
                "C": "Write directly into SAP's excise duty database tables using native HANA SQLScript triggers to avoid calling the unreleased function module.",
                "D": "Check for a Level B Classic API or alternative CDS/RAP API; if unavoidable, isolate the fallback in a thin wrapper (RAP640) and log a Customer Influence request.",
            },
            "correct": "D",
            "explanation": (
                "When no Level A successor exists in Private Edition, developers should first check for a Level B classic API or alternative released CDS/RAP objects. "
                "If an unavoidable gap remains, encapsulating the fallback in a thin, well-documented wrapper (the RAP640 mitigation pattern) keeps the main extension in ABAP Cloud and makes future replacement trivial once SAP releases an official API."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An ABAP lead is configuring a central ATC system (running on SAP BTP ABAP Environment or a central S/4HANA hub) to scan three S/4HANA Cloud Private Edition development systems for clean core compliance. "
                "How does the `SAP/abap-atc-cr-cv-s4hc` GitHub repository integrate operationally with ATC?"
            ),
            "options": {
                "A": "ATC automatically scrapes the public GitHub Pages HTML site every time a developer activates a class in Eclipse without any repository sync.",
                "B": "Admins load the target release's JSON release/classification files from the Cloudification Repository into the central ATC system to power checks.",
                "C": "The GitHub repository distributes compiled ABAP kernel patches that Basis must unpack via SAPCAR on every Private Edition application server.",
                "D": "The repository is strictly an informational HTML catalog for manual lookup and contains no machine-readable files usable by ATC check runs.",
            },
            "correct": "B",
            "explanation": (
                "The Cloudification Repository distributes structured JSON files containing released-object lists, successors, and clean core classifications per release. "
                "Importing the appropriate JSON dataset into the ATC system enables accurate centralized checking for the exact target S/4HANA Private Edition release."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A technical architect is reviewing an object in the Cloudification Repository Viewer that displays `successorClassification: concept` (or references an SAP Note/documentation concept) instead of a single 1-to-1 ABAP class name, as happens for legacy patterns like `TVARVC` or `SM30` table maintenance. "
                "Why do certain legacy objects map to a 'successor concept' rather than a single drop-in replacement class?"
            ),
            "options": {
                "A": "Because the Cloudification Repository JSON dataset is incomplete and developers should postpone remediation until one single replacement class ships.",
                "B": "Because `successorClassification: concept` indicates the legacy ECC object is permanently grandfathered as Level A inside Private Edition.",
                "C": "Because ABAP Cloud replaces the legacy paradigm (e.g., `SM30`/`TVARVC` -> RAP BC Objects, `SM36` -> Application Jobs) instead of a 1-to-1 swap.",
                "D": "Because SAP withholds official successor class names exclusively for SAP MaxAttention enterprise support customers under non-disclosure agreements.",
            },
            "correct": "C",
            "explanation": (
                "Some legacy ECC mechanisms (like `TVARVC`, `SM30`, classic spool lists, or `BDC` batch input) have no sensible 1-to-1 function module equivalent in ABAP Cloud. "
                "A concept successor guides developers to the modern clean-core architectural pattern (such as Business Configuration Maintenance Objects, RAP BOs, or Application Jobs) documented in SAP Help and SAP Notes."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A team building an on-stack ABAP Cloud extension in S/4HANA Private Edition checks two SAP objects in the Cloudification Repository: `I_BusinessPartner` (released `C1` for Use System-Internally) and `API_BUSINESS_PARTNER` (released `C2` for Use as Remote API). "
                "A junior developer attempts to call `API_BUSINESS_PARTNER` over HTTP loopback from inside on-stack ABAP Cloud to read business partner names instead of querying `I_BusinessPartner` via ABAP SQL. "
                "Why is querying the `C1`-released `I_BusinessPartner` CDS view far better than calling the `C2` remote OData API via loopback?"
            ),
            "options": {
                "A": "`C1` local CDS views execute natively in-process with HANA pushdown, LUW consistency, and zero HTTP overhead, whereas `C2` targets remote callers.",
                "B": "`C2` remote OData APIs are automatically classified as Clean Core Level D violations whenever invoked from any on-stack or side-by-side app.",
                "C": "`I_BusinessPartner` automatically synchronizes external CRM and master data hub databases every time an ABAP class runs a SELECT against it.",
                "D": "S/4HANA Cloud Private Edition blocks all `C2` remote OData services from being activated in transaction `/IWFND/V4_ADMIN` or `/IWFND/MAINT_SERVICE`.",
            },
            "correct": "A",
            "explanation": (
                "Choosing the right release contract matters: `C1` objects are optimized for local on-stack consumption with direct HANA pushdown and native LUW participation, whereas `C2` remote APIs are designed for decoupled side-by-side or third-party integrations. "
                "HTTP loopback calls inside the same S/4HANA stack add unnecessary latency, credential management, and commit-boundary complications."
            ),
        },
    ],
    "1.5": [
        {
            "difficulty": "Foundation",
            "question": (
                "An integration consultant is designing five new interfaces between an enterprise's RISE with SAP S/4HANA Cloud Private Edition system and third-party retail fuel POS and terminal automation platforms. "
                "Before proposing custom RFCs or custom OData services, the consultant needs to discover which standard SAP OData, SOAP, REST APIs, Business Events, and prepackaged Integration Suite flows already exist for the customer's exact Private Edition release. "
                "Which official SAP portal (formerly known as SAP API Business Hub) is designed for this discovery?"
            ),
            "options": {
                "A": "SAP Business Accelerator Hub (api.sap.com), filtered specifically to SAP S/4HANA Cloud Private Edition and the target release.",
                "B": "SAP GUI transaction SE37 searching all remote-enabled function modules starting with `Z_` or `Y_` inside the sandbox client.",
                "C": "SAP Software Update Manager (SUM) upgrade readiness console accessible inside the RISE with SAP cloud infrastructure portal.",
                "D": "SAP Fiori Apps Reference Library filtered exclusively by classic SAP GUI Web Dynpro transaction codes and legacy catalog IDs.",
            },
            "correct": "A",
            "explanation": (
                "SAP Business Accelerator Hub (api.sap.com, formerly SAP API Business Hub) is SAP's central catalog for discovering released OData, SOAP, and REST APIs, Business Events, CDS views, and prebuilt Integration Suite packages. "
                "Filtering explicitly for SAP S/4HANA Cloud Private Edition ensures the discovered interfaces match the customer's actual edition and release."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A functional consultant and an external mobile-app partner want to verify the exact JSON payload structure, field names, and HTTP response codes of the standard `Sales Order (A2X)` OData API before the S/4HANA Private Edition development system is even provisioned. "
                "The partner asks whether SAP offers a quick way to inspect API specifications and run live test requests without waiting for Basis to configure connectivity. "
                "Which capability of SAP Business Accelerator Hub directly supports this early design phase?"
            ),
            "options": {
                "A": "Direct SSH tunnel access into the customer's production S/4HANA HANA database for executing ad-hoc SQL table inspections remotely.",
                "B": "Automated generation of classic SAP GUI batch-input (BDC) recording scripts corresponding to every published OData V4 service.",
                "C": "The built-in sandbox ('Try Out') environment together with downloadable OpenAPI/EDMX/WSDL specs and generated client code snippets.",
                "D": "An embedded browser ABAP Eclipse IDE that compiles, activates, and transports custom RAP business objects directly to production.",
            },
            "correct": "C",
            "explanation": (
                "SAP Business Accelerator Hub provides an interactive sandbox ('Try Out') for executing sample API requests, alongside downloadable OpenAPI, EDMX, and WSDL specifications and language-specific code snippets. "
                "This lets functional leads and external integration partners validate payload designs early in the project before back-end connectivity is ready."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP developer is writing an on-stack ABAP Cloud class inside S/4HANA Cloud Private Edition and needs to know whether internal table `EKKO` or classic function module `BAPI_PO_CREATE1` has a C1 released successor. "
                "Meanwhile, an integration architect is designing an outbound interface from S/4HANA to an external logistics cloud using SAP Integration Suite. "
                "How should the two team members divide their use of the Cloudification Repository Viewer versus SAP Business Accelerator Hub?"
            ),
            "options": {
                "A": "Both team members should use only SAP Business Accelerator Hub because it catalogs every internal ABAP class and C1 local successor.",
                "B": "Both team members should use only the Cloudification Repository Viewer because it hosts prebuilt Integration Suite iFlows and sandboxes.",
                "C": "The integration architect should inspect table TADIR in SE16N, while the ABAP developer tests `EKKO` in the Business Accelerator Hub.",
                "D": "The ABAP developer uses Cloudification Repository Viewer (`PCELatest`) for internal API states; the architect uses api.sap.com for external APIs.",
            },
            "correct": "D",
            "explanation": (
                "Each tool serves a distinct primary audience: SAP Business Accelerator Hub excels for external/side-by-side APIs, Business Events, and prepackaged Integration Suite content, whereas the Cloudification Repository Viewer is authoritative for on-stack ABAP object release states (`C1`/`C0`, classic APIs, and successors)."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "While browsing SAP Business Accelerator Hub (`api.sap.com`), a functional lead discovers an attractive OData V4 API for Asset Maintenance and includes it in the interface specification for an S/4HANA Cloud Private Edition 2022 project. "
                "Weeks later during build, the Basis team cannot find that OData service anywhere in the 2022 Private Edition system. "
                "What common mistake on SAP Business Accelerator Hub most likely caused this gap?"
            ),
            "options": {
                "A": "SAP Business Accelerator Hub displays only deprecated ECC 6.0 IDoc message types and never lists actual S/4HANA OData services.",
                "B": "The lead browsed the Public Cloud catalog (or a newer Private Edition release) instead of filtering to Private Edition 2022 and its FPS.",
                "C": "OData V4 services published on api.sap.com run exclusively on SAP BTP Neo and cannot be activated inside S/4HANA Private Edition.",
                "D": "API names shown on api.sap.com are randomized marketing placeholders that never match actual technical Gateway service names in SAP.",
            },
            "correct": "B",
            "explanation": (
                "Public Cloud Edition and newer Private Edition releases often include APIs not yet shipped in older Private Edition versions such as 2022. "
                "Consultants must always verify both the product tile (SAP S/4HANA Cloud Private Edition) and the exact release/FPS availability metadata on api.sap.com before committing an API to a design."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An integration team is migrating a legacy point-to-point SAP PI/PO scenario connecting S/4HANA with SAP Ariba and a third-party tax engine to SAP Integration Suite. "
                "Instead of building every Cloud Integration iFlow and mapping artifact from scratch, the architect asks the team to check SAP Business Accelerator Hub first. "
                "What value do SAP Business Accelerator Hub's prepackaged Integration Packages provide in this scenario?"
            ),
            "options": {
                "A": "They automatically convert legacy ABAP user exits inside S/4HANA into Node.js CAP microservices deployed on SAP BTP Cloud Foundry.",
                "B": "They eliminate the need for SAP Cloud Connector by opening direct unauthenticated database firewall ports from BTP to the ERP.",
                "C": "They deliver SAP-maintained, configurable iFlows and mappings copyable directly into Integration Suite, speeding clean-core delivery.",
                "D": "They replace the S/4HANA pricing and tax calculation engine with a static JSON lookup file hosted permanently on api.sap.com.",
            },
            "correct": "C",
            "explanation": (
                "SAP Business Accelerator Hub hosts hundreds of SAP-standard Integration Packages containing ready-to-configure Cloud Integration iFlows, mappings, and documentation. "
                "Adopting standard packages keeps the integration dimension clean core compliant and dramatically cuts build and upgrade effort."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A side-by-side CAP developer needs to react in near real time whenever a Maintenance Notification is created or changed in S/4HANA Cloud Private Edition 2023, rather than polling an OData API every 30 seconds. "
                "The developer opens SAP Business Accelerator Hub to check if S/4HANA ships a standard event-driven option. "
                "Which artifact category on SAP Business Accelerator Hub should the developer inspect?"
            ),
            "options": {
                "A": "The Events tab under S/4HANA Cloud Private Edition, documenting CloudEvents-compliant Business Events consumable via Advanced Event Mesh.",
                "B": "The Classic IDoc Segment Editor tab, which automatically deploys synchronous RFC listeners onto SAP BTP Cloud Foundry spaces.",
                "C": "The ABAP Workbench Transport Log tab, which streams SE09 transport release events directly into external third-party webhook URLs.",
                "D": "The SAP GUI Screen Personas catalog, which injects asynchronous JavaScript webhook alerts inside end-user desktop web browsers.",
            },
            "correct": "A",
            "explanation": (
                "SAP Business Accelerator Hub catalogs standard Business Events alongside synchronous OData/SOAP/REST APIs, including event type names, topic patterns, and JSON CloudEvents payload schemas. "
                "Leveraging standard events avoids wasteful polling and decouples side-by-side BTP applications cleanly."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An enterprise architect is evaluating two OData APIs for Business Partner integration on SAP Business Accelerator Hub: an older OData V2 API marked 'Deprecated' and a newer OData V4 API marked 'Active'. "
                "A legacy third-party middleware vendor prefers the deprecated V2 service because their developer already has a sample script from 2019. "
                "Why should the clean core governance board insist on using the active OData V4 successor shown on api.sap.com?"
            ),
            "options": {
                "A": "Deprecated OData V2 APIs are automatically deleted overnight without notice the exact moment a deprecation banner appears on api.sap.com.",
                "B": "Active OData V4 APIs receive ongoing enhancements, avoid future decommission rework, and offer compact JSON payloads and deep operations.",
                "C": "SAP Integration Suite Cloud Integration adapters are technically unable to parse XML or JSON responses returned by OData V2 services.",
                "D": "OData V2 services bypass all S/4HANA PFCG authorization objects and expose sensitive company code records to unauthenticated callers.",
            },
            "correct": "B",
            "explanation": (
                "SAP Business Accelerator Hub explicitly publishes API lifecycle states (Active, Deprecated, Decommissioned) and points to successor APIs. "
                "Building new integrations on active OData V4 APIs prevents immediate technical debt and ensures full long-term SAP support and innovation."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A security architect reviewing a proposed side-by-side BTP integration asks the developer which communication scenario, technical service name, and authentication methods are required on S/4HANA Cloud Private Edition to consume a specific OData API found on api.sap.com. "
                "Where on SAP Business Accelerator Hub can the team quickly locate the technical activation details and linked SAP Help documentation for that API?"
            ),
            "options": {
                "A": "Only by opening a Priority-1 SAP support ticket in SAP for Me, because technical Gateway service names are redacted on api.sap.com.",
                "B": "By decompiling the minified JavaScript source bundle of the api.sap.com landing page inside Chrome DevTools network inspector.",
                "C": "By running transaction SU53 repeatedly in the sandbox tenant until every missing Gateway service and authorization object appears.",
                "D": "In the API's Overview, Configuration Details, and API Reference tabs on api.sap.com, linking technical service names and SAP Help docs.",
            },
            "correct": "D",
            "explanation": (
                "Each API detail page on SAP Business Accelerator Hub provides structured Overview, Configuration Details, API Reference, and linked SAP Help documentation. "
                "These tell Private Edition Basis and integration teams the exact technical service name (for `/IWFND/MAINT_SERVICE` or `/IWFND/V4_ADMIN`), supported authentication, and relevant authorization/setup notes."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A data-modeling architect building an embedded analytics dashboard and an external SAP Datasphere extraction wants to discover which standard, released CDS views SAP delivers for Finance and Supply Chain on S/4HANA Cloud Private Edition. "
                "Besides inspecting ADT, how does SAP Business Accelerator Hub assist in discovering analytical and extraction-enabled CDS views?"
            ),
            "options": {
                "A": "It provides a CDS Views category for S/4HANA to search released views, inspect field semantics, and check data-extraction annotations.",
                "B": "It automatically converts any selected analytical CDS view into a physical transparent database table inside the SAP HANA schema.",
                "C": "It blocks CDS view browsing for S/4HANA Cloud Private Edition and publishes exclusively SOAP web services for on-premise releases.",
                "D": "It requires installing an Eclipse ADT browser extension locally before any CDS view metadata or catalog search results can load.",
            },
            "correct": "A",
            "explanation": (
                "Beyond OData/SOAP APIs and events, SAP Business Accelerator Hub publishes released CDS Views (including extraction-capable views for Datasphere/analytics), complete with field definitions, associations, and capability tags."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A CAP developer is building a side-by-side BTP extension that calls the S/4HANA `API_PURCHASEORDER_PROCESS_SRV` service. "
                "The developer wants strongly typed local service definitions and mockable schemas inside SAP Business Application Studio without manually hand-coding hundreds of entity properties. "
                "What clean engineering workflow connects SAP Business Accelerator Hub directly to CAP development?"
            ),
            "options": {
                "A": "Copy-paste HTML property tables from the api.sap.com web page into a local CSV file and parse them manually at Node.js startup.",
                "B": "Connect SAP Business Application Studio directly to S/4HANA production via RFC to scrape DDIC transparent tables into SQLite.",
                "C": "Ask Basis to disable CSRF token checks and OData schema validation on S/4HANA so untyped arbitrary JSON strings can be posted freely.",
                "D": "Download the EDMX/OpenAPI spec from api.sap.com (or BAS Service Center) and run `cds import` to generate typed CSN schemas and mocks.",
            },
            "correct": "D",
            "explanation": (
                "Downloading the EDMX or OpenAPI specification from SAP Business Accelerator Hub—or consuming it through Business Application Studio's Service Center—and running `cds import` generates exact, strongly typed CAP service definitions. "
                "This eliminates manual schema drift and enables local mocking before live S/4HANA connectivity is configured."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "During an interface architecture review for an oil and gas Private Edition landscape, an integration lead finds that a specific niche IS-Oil terminal scheduling entity has no standard OData or SOAP API listed on SAP Business Accelerator Hub. "
                "A developer immediately proposes exposing a classic custom RFC directly to external cloud partners over the internet. "
                "What clean core architectural pattern should the lead recommend instead?"
            ),
            "options": {
                "A": "Expose the classic custom RFC directly to external terminal partners through an unencrypted DMZ port to minimize interface build time.",
                "B": "Confirm no standard API/event exists on api.sap.com, then build a custom RAP OData V4 API (Level A/B wrapper) exposed via Integration Suite.",
                "C": "Grant external terminal scheduling partners direct SAP GUI dialog accounts so they can enter schedules manually into IS-Oil screens.",
                "D": "Configure an SAP HANA database trigger to dump raw SAP cluster tables to a public cloud storage bucket every five minutes for partners.",
            },
            "correct": "B",
            "explanation": (
                "When SAP Business Accelerator Hub confirms no standard API covers a specialized industry requirement in Private Edition, the clean core pattern is to build a governed custom OData/RAP API (Level A, or encapsulating a Level B classic API where unavoidable) and expose it via SAP Integration Suite / API Management rather than leaking raw custom RFCs."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An enterprise architect is evaluating a complex Order-to-Cash integration blueprint on SAP Business Accelerator Hub and notices SAP publishes not only individual APIs, but also Business Processes (E2E reference architectures) and BAPI/IDoc/OData comparisons for SAP S/4HANA Cloud Private Edition. "
                "When deciding between a listed SOAP API, an OData V4 API, and a Business Event for syncing delivery status updates to an external customer portal, which selection criteria best reflect clean core integration principles?"
            ),
            "options": {
                "A": "Always choose SOAP over OData and Events because XML payloads automatically score higher than JSON under Clean Core Levels A-D.",
                "B": "Always pick whichever interface existed earliest in ECC 6.0 so legacy middleware schemas never require updating during the migration.",
                "C": "Use Business Events for decoupled status notifications (with OData V4 callbacks for enrichment) and active OData V4 for synchronous queries.",
                "D": "Combine SOAP, OData V4, and Business Events simultaneously for every delivery update so the external portal gets triple-redundant copies.",
            },
            "correct": "C",
            "explanation": (
                "Clean core integration aligns communication style with business need: Business Events decouple state-change notifications without polling, and active OData V4 APIs provide lightweight, standardized synchronous reads/writes when enrichment or real-time queries are required. "
                "SAP Business Accelerator Hub lets architects inspect all three options side by side for the target Private Edition release."
            ),
        },
    ],
    "1.6": [
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP development manager on a RISE with SAP S/4HANA Cloud Private Edition project wants an automated, objective way to scan 1,800 legacy ECC custom programs for cloud readiness—identifying forbidden classic ABAP syntax and calls to unreleased SAP objects—before planning remediation sprints. "
                "Which SAP standard tool and check variant are specifically built for running this mass cloud-readiness assessment over legacy custom code?"
            ),
            "options": {
                "A": "Transaction ST05 SQL Performance Trace using the default HANA database buffer inspection variant.",
                "B": "Transaction SPAU_ENH using the standard post-upgrade enhancement and modification adjustment filter.",
                "C": "ABAP Test Cockpit (ATC) executing SAP's standard `ABAP_CLOUD_READINESS` check variant over legacy packages.",
                "D": "SAP Cloud ALM Health Monitoring configured with the default BTP Cloud Foundry Java heap profile.",
            },
            "correct": "C",
            "explanation": (
                "SAP provides the `ABAP_CLOUD_READINESS` ATC check variant specifically for mass runs across existing/legacy custom code to evaluate cloud readiness, highlight non-released SAP object usages, and identify syntax incompatible with ABAP Cloud."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A development team is starting greenfield on-stack ABAP Cloud development in S/4HANA Cloud Private Edition 2023 and wants to establish a custom standard ATC check variant that runs automatically whenever developers check code in Eclipse ADT or release transport requests. "
                "According to SAP's ATC governance recommendations, which standard SAP check variant serves as the recommended template for building a customer's standard ATC variant for new ABAP Cloud developments?"
            ),
            "options": {
                "A": "`DEFAULT_SYNTAX_ONLY`, because clean core requires disabling security and performance checks to speed up daily transport releases.",
                "B": "`ABAP_CLOUD_DEVELOPMENT_DEFAULT`, SAP's baseline quality, security, and cloud-development template for a custom standard variant.",
                "C": "`S4HANA_READINESS_1709`, because older S/4HANA migration variants enforce stricter cloud-readiness rules than modern ABAP Cloud checks.",
                "D": "`SAP_GUI_COMPATIBILITY`, which verifies that every newly created RAP business object also generates a classic Dynpro transaction.",
            },
            "correct": "B",
            "explanation": (
                "SAP's ATC governance guidance explicitly recommends using `ABAP_CLOUD_DEVELOPMENT_DEFAULT` as the template when creating a custom standard ATC variant for gating new ABAP Cloud developments, whereas `ABAP_CLOUD_READINESS` is intended for mass assessment runs over legacy custom code."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "In August 2025, SAP introduced a dedicated 'Clean Core' ATC check capability for SAP Cloud ERP Private (referenced in SAP Note 3565942 and the Cloudification Repository README), complementing the earlier Cloud Readiness check. "
                "Why was this dedicated Clean Core check approach particularly valuable for S/4HANA Cloud Private Edition customers compared to running only `ABAP_CLOUD_READINESS`?"
            ),
            "options": {
                "A": "It evaluates Usage of APIs and Allowed Enhancement Technologies across Levels A-D, distinguishing Level B classic APIs from Level C/D debt.",
                "B": "It automatically deletes every legacy Z-program in production that fails a cloud-readiness check without requiring change-board approval.",
                "C": "It removes the need for Eclipse ADT entirely by enabling full ABAP Cloud development directly inside classic SAP GUI transaction SE38.",
                "D": "It exempts all industry-solution IS-Oil packages from clean core governance so Private Edition landscapes never report ATC errors.",
            },
            "correct": "A",
            "explanation": (
                "`ABAP_CLOUD_READINESS` checks strictly against ABAP Cloud (Level A) compliance, flagging all non-released APIs together. "
                "The Clean Core ATC check for Private Edition (SAP Note 3565942) adds granular visibility across Clean Core Levels A-D by evaluating both 'Usage of APIs' and 'Allowed Enhancement Technologies', enabling practical remediation prioritization."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A Basis administrator is configuring ATC in an S/4HANA Cloud Private Edition development system to enforce clean core quality gates. "
                "Currently, developers can run ATC manually in ADT if they remember to do so, and several non-compliant classic enhancements have already slipped into Quality Assurance. "
                "What ATC governance mechanism prevents non-compliant custom code from leaving the development system?"
            ),
            "options": {
                "A": "Sending a monthly PDF summary email to team leads after non-compliant transports have already been imported into Production.",
                "B": "Revoking Eclipse ADT user licenses automatically whenever a developer triggers more than five Priority 3 ATC warnings.",
                "C": "Disabling CTS transport recording in SE09 so all custom development remains permanently trapped inside local `$TMP` packages.",
                "D": "Enabling ATC checks upon CTS transport release, blocking release on Priority 1/2 clean-core findings unless a formal exemption is approved.",
            },
            "correct": "D",
            "explanation": (
                "Configuring ATC to execute automatically during transport release in CTS turns clean core standards into an enforceable quality gate. "
                "Priority 1/2 errors block release until fixed or formally approved through ATC's dual-control exemption workflow."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An enterprise has four S/4HANA Cloud Private Edition development systems (Core ERP, IS-Oil Downstream, Regional Finance, and Sandbox) running different Support Package levels. "
                "The technical lead wants to run consistent, up-to-date clean core and S/4HANA readiness ATC checks across all four landscapes without installing the latest ATC check infrastructure separately on every checked system. "
                "What ATC deployment architecture does SAP recommend for this scenario?"
            ),
            "options": {
                "A": "Deploy a Central ATC Check System (recent ABAP Platform hub or SAP BTP ABAP Environment) running remote ATC checks over RFC.",
                "B": "Export all ABAP source code into ZIP archives every Friday afternoon and scan them with custom regex scripts on a laptop.",
                "C": "Migrate all four S/4HANA development systems onto SAP BTP Cloud Foundry Node.js runtimes before running any static code checks.",
                "D": "Install four independent third-party code linters on developer workstations that ignore SAP Cloudification Repository datasets.",
            },
            "correct": "A",
            "explanation": (
                "SAP's recommended enterprise setup is a Central ATC Check System (on SAP BTP ABAP Environment or a central modern ABAP system) performing remote ATC runs via RFC. "
                "This keeps ATC check logic and Cloudification Repository datasets centrally updated while checking multiple managed systems consistently."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A developer building a governed Level B classic wrapper class in S/4HANA Cloud Private Edition (calling a classified classic BAPI because no Level A API exists yet) triggers a blocking ATC finding when trying to release the transport under the team's strict clean core variant. "
                "The architecture board has reviewed and approved this specific wrapper as a documented temporary exception until SAP delivers a Level A API. "
                "How should this approved exception be handled in ATC?"
            ),
            "options": {
                "A": "Disable the entire ATC check variant globally across the development system so the blocked transport can be released immediately.",
                "B": "Insert pragma `##NO_TEXT` at the top of the wrapper class so ATC skips all released-API usage checks across the entire package.",
                "C": "Reassign the custom wrapper class into a standard SAP package like `BASIS` so ATC excludes it from customer namespace scans.",
                "D": "Request a targeted ATC exemption scoped to that specific finding/object with clear justification and dual-control quality-manager approval.",
            },
            "correct": "D",
            "explanation": (
                "ATC includes a formal exemption workflow with requester justification, narrow scope (specific finding/object rather than whole-package suppression), and separate approver sign-off. "
                "This preserves strict gating for everyone else while maintaining an auditable register of approved Level B mitigations."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "During an ATC mass clean core run over legacy code in a Private Edition system, the engineering lead wants to separate 'newly created custom code since project kickoff' from '15-year-old legacy ECC code' so the team can apply zero-tolerance blocking gates on new developments without halting emergency production fixes on old code. "
                "What standard ATC capability supports managing legacy findings separately from new development findings?"
            ),
            "options": {
                "A": "Deleting all legacy custom programs from table TADIR temporarily before running ATC checks on newly created transports.",
                "B": "Scheduling ATC mass checks only once per year right after the annual S/4HANA release upgrade window has already closed.",
                "C": "Using the ATC Baseline to freeze existing legacy findings so transport gates strictly block newly introduced violations while tracking debt.",
                "D": "Changing the original author of all legacy ECC programs to user `DDIC` so ATC automatically treats them as SAP standard code.",
            },
            "correct": "C",
            "explanation": (
                "The ATC Baseline feature lets organizations freeze existing legacy findings into a baseline (as suppressed/exempted findings or lower priority) so transport gates immediately block any new violations without paralyzing urgent maintenance of legacy objects. "
                "Meanwhile, remediation waves can still query and burn down the baseline."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An ABAP developer runs ATC on an ABAP Cloud package (Language Version 5) in Eclipse ADT and asks why ATC is still necessary if the ABAP Cloud compiler already rejects calls to unreleased SAP APIs and forbidden classic statements at activation time. "
                "What critical value does ATC add beyond what the ABAP Cloud language version compiler enforces?"
            ),
            "options": {
                "A": "ATC is completely redundant for ABAP Cloud packages and should be turned off to avoid running duplicate compiler syntax checks.",
                "B": "ATC also checks security risks (SQL injection, auth), HANA performance, RAP/CDS quality, and central clean-core KPI reporting.",
                "C": "ATC automatically builds and deploys SAP Fiori UI5 applications to SAP Build Work Zone whenever an ABAP class activates cleanly.",
                "D": "ATC grants ABAP Cloud developers temporary compiler permission to call unreleased Level C internal function modules in ADT.",
            },
            "correct": "B",
            "explanation": (
                "While the ABAP Cloud compiler strictly prevents unreleased API calls and obsolete statements inside Language Version 5 objects, ATC covers a much broader quality and governance surface: security checks, HANA performance, RAP/CDS consistency, classic-package clean core levels (A-D), and centralized audit reporting."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A Basis consultant sets up the August 2025 Clean Core ATC check variant on a Private Edition 2023 system, following SAP Note 3565942, and notices that the variant name recommended in a community blog differs slightly from the exact delivered variant names visible in transaction `SCI` / `ATC`. "
                "What is the best operational practice before wiring the check variant into transport release gates across the landscape?"
            ),
            "options": {
                "A": "Hardcode the community blog's variant name directly into transport exit code without checking transaction `SCI` in the system.",
                "B": "Assume the August 2025 Clean Core check is permanently unavailable on Private Edition and disable all ATC transport gates.",
                "C": "Copy a legacy ECC 6.0 Unicode syntax variant in `SCI` and rename it to `CLEAN_CORE` without updating its underlying checks.",
                "D": "Confirm the exact delivered Clean Core variant and Note 3565942 prerequisites in the target ATC system, copy to a `Z_` variant, and pilot it.",
            },
            "correct": "D",
            "explanation": (
                "Because ATC check variant names and check parameters depend on the exact ABAP Platform / SAP_BASIS support package and imported Cloudification Repository content, teams must confirm the exact delivered variant in their own ATC system, copy it into a governed `Z_` standard variant, and pilot it before turning on blocking transport gates."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An enterprise has configured Clean Core ATC checks across its Private Edition development system and wants to connect ATC findings to developer productivity and automated remediation during a brownfield S/4HANA conversion. "
                "When developers inspect ATC findings for non-released APIs or obsolete syntax in Eclipse ADT, which capability accelerates remediation directly inside the IDE?"
            ),
            "options": {
                "A": "Exporting ATC results to Microsoft Word tables and manually rewriting each flagged statement inside SAP GUI transaction SE38.",
                "B": "ADT's ATC Problems view with automated Quick Fixes and Cloudification Repository successor links, plus the Custom Code Migration app.",
                "C": "Running transaction SGEN after every transport to automatically rewrite classic BAPIs into managed RAP behavior implementations.",
                "D": "Activating automatic SAP HANA database triggers that rewrite non-compliant ABAP source code in production whenever dumps occur.",
            },
            "correct": "B",
            "explanation": (
                "Eclipse ADT displays ATC findings inline alongside code, provides one-click Quick Fixes for many common S/4HANA and clean core adaptation patterns, and shows Cloudification Repository successor guidance. "
                "Paired with the Custom Code Migration app (scoping via SUSG/SCMON), teams can drive structured, high-velocity remediation."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A Clean Core PMO lead wants to present a quarterly Clean Core KPI dashboard to the CIO showing the percentage of custom objects in Levels A, B, C, and D across an S/4HANA Private Edition estate. "
                "During review, the technical architect notices that ATC reported 1,100 findings on custom programs that have zero executions in production over the past 18 months. "
                "How should the team refine its ATC-based Clean Core KPI and remediation workflow to avoid wasting budget on dead code?"
            ),
            "options": {
                "A": "Combine ATC Clean Core results with SCMON/SUSG production usage data (via Custom Code Migration app) to retire unused dead code first.",
                "B": "Delete ATC findings for every custom program created more than five years ago regardless of whether business users still run it daily.",
                "C": "Reclassify all unused custom programs as Clean Core Level A in the executive dashboard so quarterly compliance scores rise immediately.",
                "D": "Run SCMON inside the development sandbox for 24 hours to decide which production custom programs can be safely decommissioned.",
            },
            "correct": "A",
            "explanation": (
                "Production usage telemetry from SCMON/SUSG is essential alongside ATC static analysis: typically 30-60% of legacy ECC custom code is completely unused. "
                "Retiring dead code eliminates Level C/D findings permanently at minimal cost instead of refactoring unused programs."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "In a Private Edition 2023 landscape, an architect designs a two-package software component strategy: Package `Z_EXT_CLOUD` uses ABAP for Cloud Development (Language Version 5) for new RAP apps, while Package `Z_WRAP_CLASSIC` uses Standard ABAP strictly for thin, governed Level B classic API wrappers. "
                "How should ATC check variants and governance rules be tailored across these two packages?"
            ),
            "options": {
                "A": "Run ATC strictly on `Z_EXT_CLOUD` and completely exclude `Z_WRAP_CLASSIC` from checks so developers can call any object in wrappers.",
                "B": "Assign an empty check variant to both packages because package separation alone guarantees upgrade-safe clean core compliance.",
                "C": "Enforce ABAP Cloud checks on `Z_EXT_CLOUD` and Clean Core Check on `Z_WRAP_CLASSIC`—allowing approved Level B APIs while blocking Level C/D.",
                "D": "Switch `Z_WRAP_CLASSIC` to Language Version 5 and set a kernel profile parameter disabling the compiler's released-API enforcement.",
            },
            "correct": "C",
            "explanation": (
                "Without ATC governance on the classic wrapper package, developers could quietly slip Level C internal calls or Level D enhancements inside wrappers and defeat the entire architecture. "
                "Applying the Clean Core Check variant to `Z_WRAP_CLASSIC` ensures wrappers stay strictly within approved Level B classic APIs (or formally exempted exceptions) while `Z_EXT_CLOUD` remains pure Level A."
            ),
        },
    ],
    "1.7": [
        {
            "difficulty": "Foundation",
            "question": (
                "During the Explore phase of a RISE with SAP S/4HANA Cloud Private Edition transformation, a senior functional lead schedules workshops using the company's 2012 ECC Business Blueprint documents and asks business users to list every custom screen, report, and button they want recreated in S/4HANA. "
                "The Clean Core Architect steps in and warns that this approach is the single biggest source of future clean core debt. "
                "What workshop approach should the functional lead run instead?"
            ),
            "options": {
                "A": "A blank-sheet custom requirements gathering session logging every legacy ECC Z-transaction straight into the RICEFW build backlog.",
                "B": "A technical ABAP source code walkthrough where business process owners review legacy ECC programs line by line to validate old logic.",
                "C": "A deferred-scope workshop where standard S/4HANA configuration is postponed until after all legacy custom extensions are rebuilt.",
                "D": "Standard-first Fit-to-Standard workshops demonstrating live SAP Best Practices in a starter system and challenging every perceived gap.",
            },
            "correct": "D",
            "explanation": (
                "Most clean-core debt originates in functional gap decisions during Explore rather than in coding. "
                "Fit-to-Standard workshops flip the traditional blueprint mindset by starting from live SAP Best Practices standard processes and requiring rigorous justification before accepting any custom delta."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A functional consultant is preparing for a series of Order-to-Cash and IS-Oil Secondary Distribution Fit-to-Standard workshops on S/4HANA Cloud Private Edition. "
                "The consultant wants to ensure business stakeholders engage productively and do not default to demanding legacy ECC clones. "
                "Which preparation activities are essential before running an effective Fit-to-Standard workshop?"
            ),
            "options": {
                "A": "Review SAP Best Practices scope items/flows, prep a working sandbox with demo data, align leads on clean core, and note legal deltas.",
                "B": "Ask developers to copy all legacy ECC Z-programs into the sandbox first so users can compare old and new custom screens side by side.",
                "C": "Distribute blank Excel specification templates and ask business users to define exact Z-table column names they want built in S/4HANA.",
                "D": "Skip live system demonstrations entirely during Explore and rely on high-level marketing slide decks until Realize testing starts.",
            },
            "correct": "A",
            "explanation": (
                "Successful Fit-to-Standard workshops depend on thorough preparation: reviewing SAP Best Practices process diagrams and test scripts, verifying a working demo environment with relatable data, and aligning stakeholders on standard-first decision criteria upfront."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "In a Procurement Fit-to-Standard workshop, a regional buyer demands a custom ABAP Z-report replicating an old ECC ALV grid that lists open purchase orders by plant, buyer, and delivery variance. "
                "The functional consultant investigates and sees that the standard S/4HANA Fiori app 'Monitor Purchase Order Items' plus a saved public filter variant already covers 95% of the columns, and the remaining column can be added via Key User Custom Fields. "
                "What clean core decision hierarchy should the functional consultant apply?"
            ),
            "options": {
                "A": "Approve the custom Z-report immediately to keep stakeholder satisfaction high during Explore and avoid challenging legacy habits.",
                "B": "Commission a side-by-side SAP BTP CAP dashboard replicating EKKO and EKPO solely to match legacy ECC ALV grid column colors.",
                "C": "Adopt the standard Fiori app and saved variant first, add the missing field via Key User Custom Fields, and reject the redundant Z-report.",
                "D": "Modify the standard Fiori app's SAP-delivered ABAP CDS view directly in ADT to hardcode the regional buyer's preferred column order.",
            },
            "correct": "C",
            "explanation": (
                "Functional consultants protect the clean core by applying a strict resolution hierarchy: standard SAP capabilities and configuration first, lightweight Key User Extensibility second, and custom developer/BTP extensions only for genuine, high-value gaps that standard cannot meet."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "During an IS-Oil Finance workshop, a controller insists that an automated journal-entry approval workflow must route through five custom Z-tables because 'our auditors have always seen that exact screen since 2008.' "
                "The functional consultant checks the actual statutory audit mandate and confirms auditors only require segregation of duties, timestamped approval logs, and threshold routing—all natively delivered by S/4HANA Flexible Workflow. "
                "How should the functional consultant classify and resolve this perceived gap?"
            ),
            "options": {
                "A": "Classify it as a mandatory legal modification and request an SSCR key to alter standard S/4HANA journal entry posting screens.",
                "B": "Challenge the legacy habit by demoing standard S/4HANA Flexible Workflow with audit logs, proving compliance via configuration alone.",
                "C": "Build both standard S/4HANA Flexible Workflow and the five legacy Z-tables in parallel so auditors can pick either screen freely.",
                "D": "Escalate immediately to the ABAP team to rebuild the 2008 custom module pool and five Z-tables using ABAP Cloud and RAP.",
            },
            "correct": "B",
            "explanation": (
                "A core skill of clean-core functional consulting is separating genuine regulatory or differentiating business outcomes from legacy ECC implementation habits. "
                "Demonstrating how standard S/4HANA Flexible Workflow fulfills the actual audit control eliminates five unnecessary custom tables permanently."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A retail fuels division operates across three countries and each country lead arrives at Fit-to-Standard workshops requesting completely different custom pricing validation exits for minor local preferences that are not legally mandated. "
                "The template lead is worried that approving three divergent custom designs will splinter the global template and create long-term clean core debt. "
                "How does the business process dimension of clean core guide the functional lead here?"
            ),
            "options": {
                "A": "Approve all three divergent custom pricing exits as long as ABAP developers place each country's code in a separate package.",
                "B": "Harmonize processes onto one standard template first, use configuration for legal deltas, and route preferences to Template Governance.",
                "C": "Provision three separate S/4HANA Private Edition production instances so each country can customize standard SAP code independently.",
                "D": "Allow each country to run an unmanaged spreadsheet pricing workaround outside SAP and upload bulk journal postings at month-end.",
            },
            "correct": "B",
            "explanation": (
                "The business process dimension of clean core emphasizes harmonizing and standardizing processes before extending software. "
                "Channeling local non-regulatory preferences through template governance prevents fragmented custom logic and preserves upgrade simplicity."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "In a Fit-to-Standard backlog review, a functional consultant has identified 40 delta items. "
                "To keep the core clean, the PMO introduces a mandatory 'Gap Challenge Questionnaire' that every delta item must pass before it can enter the RICEFW build backlog. "
                "Which set of questions best distinguishes a legitimate clean-core extension candidate from an avoidable customization?"
            ),
            "options": {
                "A": "Does the ABAP developer already know classic SE38? How fast can we clone the ECC program? Can we request an ATC exemption?",
                "B": "Can we bypass the architecture review board? Does it require an SSCR key? Will users complain if a button changes position?",
                "C": "Is it legally required or truly differentiating? Can standard config/process change or Key User tools meet it before custom build?",
                "D": "Has this custom Z-report existed in ECC for over ten years? Did the former IT director sign off on it in the 2014 blueprint?",
            },
            "correct": "C",
            "explanation": (
                "Effective gap governance challenges every delta on business value (regulatory mandate or true differentiation), standard process/configuration alternatives, and Key User options before authorizing custom developer or side-by-side build."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A logistics functional consultant discovers that S/4HANA Private Edition's standard Transportation Management process covers 90% of a bulk fuel dispatching scenario, leaving one genuinely differentiating business need: computing a proprietary dynamic terminal-slot penalty score based on custom partner SLA tiers. "
                "The consultant agrees this cannot be met by configuration alone. "
                "What is the functional consultant's clean-core responsibility when handing this approved gap to the architecture and development team?"
            ),
            "options": {
                "A": "Document business outcome, inputs/outputs, trigger point, and SLA rules without prescribing table hacks, then co-design a Level A option.",
                "B": "Write technical pseudo-code specifying direct SQL UPDATE statements against standard SAP delivery tables so developers save time.",
                "C": "Instruct developers to clone the standard SAP shipment transaction into a Z-transaction so the penalty score runs inline on screen.",
                "D": "Hand over a one-line ticket stating 'make it behave like ECC' and disengage from architecture reviews until User Acceptance Testing.",
            },
            "correct": "A",
            "explanation": (
                "Clean core functional specifications describe business intent, inputs, outputs, and process events rather than dictating fragile legacy technical hacks. "
                "Partnering with architects ensures genuine differentiators are built cleanly at Level A using the most appropriate extensibility pattern."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "During an S/4HANA Private Edition Explore phase, a functional lead notices that business users repeatedly reject standard Fiori apps during Fit-to-Standard demos simply because fields appear in different tab positions than in classic ECC GUI transactions (`VA01`, `ME21N`, `MIGO`). "
                "Rather than approving custom UI5 rebuilds or falling back to classic GUI screens with custom screen exits, what clean core capability should the functional consultant demonstrate?"
            ),
            "options": {
                "A": "Modifying SAP's standard Fiori UI5 repository JavaScript source code directly inside classic ABAP Workbench transaction SE80.",
                "B": "Building a brand-new freestyle SAPUI5 application on SAP BTP for every standard Fiori app whose field layout differs from ECC.",
                "C": "Disabling the SAP Fiori Launchpad permanently and restricting all end users exclusively to classic SAP GUI desktop transactions.",
                "D": "Key User UI Adaptation (Adapt UI) and saved Fiori views to hide, reorder, and relabel fields cleanly at Level A without custom code.",
            },
            "correct": "D",
            "explanation": (
                "Key User UI Adaptation (`Adapt UI`) allows functional key users to tailor standard Fiori screen layouts—hiding unused fields, reordering sections, and relabeling elements—in an upgrade-safe Level A manner. "
                "This solves usability resistance quickly without resorting to custom UI development or legacy screen exits."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A programme director observes that the Finance functional team achieved 92% Fit-to-Standard adoption, whereas the Plant Maintenance team logged 65 custom RICEFW development requests in two weeks. "
                "Upon reviewing the Plant Maintenance backlog, the Clean Core Lead sees that 38 of the 65 requests are minor field additions, print-form logo tweaks, and custom validation rules on standard Maintenance Orders. "
                "What root cause in the Plant Maintenance team's clean core execution does this pattern reveal?"
            ),
            "options": {
                "A": "Plant Maintenance in S/4HANA Cloud Private Edition does not support any Key User Extensibility apps or output form configuration.",
                "B": "Standard SAP Fiori output forms cannot display company logos without creating classic SAPscript core modifications in SE71.",
                "C": "The team bypassed standard Output Management and Key User Extensibility (Custom Fields/Logic/Forms), routing minor gaps to RICEFW.",
                "D": "The Plant Maintenance team activated too many SAP Best Practices scope items during Explore, causing duplicate RICEFW entries.",
            },
            "correct": "C",
            "explanation": (
                "Many bloated RICEFW backlogs occur when functional consultants are unfamiliar with S/4HANA's native Key User Extensibility and Output Management capabilities and default to raising ABAP development specs for simple field additions, validations, and form layouts."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An oil and gas company migrating to S/4HANA Cloud Private Edition has a genuine regulatory requirement to compute local excise duty exemptions during bulk fuel invoicing, and a functional consultant is reviewing two competing solution proposals during Design Authority. "
                "Proposal 1 modifies a standard SAP pricing include to inject custom logic directly (2 weeks build). "
                "Proposal 2 configures a standard condition type combined with a clean-core released pricing BAdI / custom routine framework and a Business Configuration Maintenance Object for tax exemption rates (3.5 weeks build). "
                "How should the functional consultant advise the steering committee?"
            ),
            "options": {
                "A": "Recommend Proposal 2: standard condition config plus released pricing extension points and a BC object stays Level A with lower lifecycle TCO.",
                "B": "Recommend Proposal 1 because saving 1.5 weeks during Realize outweighs multi-year upgrade remediation, testing, and SPAU conflict risk.",
                "C": "Reject both proposals and instruct billing clerks to calculate every excise duty exemption manually in external spreadsheets permanently.",
                "D": "Approve Proposal 1 now with an informal verbal promise to rewrite it cleanly after hypercare without reserving budget or sprint capacity.",
            },
            "correct": "A",
            "explanation": (
                "Short-term build savings from a Level D core modification are rapidly erased by upgrade rework, SPAU conflicts, regression testing, and audit risk. "
                "Combining standard S/4HANA pricing configuration with released extension points and a RAP-based Business Configuration object delivers an upgrade-safe Level A solution."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "During an Explore phase Fit-to-Standard review, a functional lead encounters a genuine gap where S/4HANA Private Edition lacks a standard capability today, but the SAP Roadmap Explorer shows SAP plans to deliver that exact feature in the upcoming annual S/4HANA release 10 months after go-live. "
                "The business still needs an interim way to operate at go-live. "
                "Which clean-core-aligned functional and architectural decision best handles this temporary gap?"
            ),
            "options": {
                "A": "Modify SAP standard source code directly so the interim screen feels native, even though it will collide with SAP's upcoming release.",
                "B": "Build a sprawling, tightly coupled custom Z-module permanently replacing standard SAP functionality so SAP's upcoming feature is ignored.",
                "C": "Postpone the entire enterprise S/4HANA go-live by 14 months regardless of the business case or ECC mainstream maintenance deadlines.",
                "D": "Use a lightweight interim bridge (manual process, Key User CBO, or decoupled Level A extension) with an explicit sunset plan upon upgrade.",
            },
            "correct": "D",
            "explanation": (
                "Checking the SAP Roadmap Explorer is a hallmark of strategic Fit-to-Standard consulting. "
                "When SAP standard functionality is imminent, choosing a low-cost, cleanly decoupled interim bridge with a formal sunset date avoids sinking heavy build effort into custom code that will soon become obsolete—and ensures zero upgrade conflict."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A global RISE with SAP programme wants to prevent 'backdoor customization' during the Realize and Run phases—where functional leads approve clean Fit-to-Standard designs in Explore, but later quietly submit Change Requests that reintroduce legacy ECC workarounds under delivery pressure. "
                "Which governance design keeps functional decisions aligned with clean core throughout the full lifecycle?"
            ),
            "options": {
                "A": "Disband the Design Authority at the end of Explore so functional teams can hand Change Requests directly to ABAP developers faster.",
                "B": "Embed a persistent Clean Core Quality Gate in Change Request governance (via Cloud ALM) requiring Fit-to-Standard and level sign-off.",
                "C": "Authorize functional leads to approve Level D standard modifications unilaterally whenever the build estimate is under five person-days.",
                "D": "Freeze all SAP IMG configuration changes permanently after Explore so no legitimate business requirement can ever enter S/4HANA.",
            },
            "correct": "B",
            "explanation": (
                "Clean core erodes quickly if governance ends after Explore. "
                "Maintaining a lightweight but mandatory Clean Core Quality Gate inside ongoing Change Request management (tracked in SAP Cloud ALM) ensures every post-Explore enhancement undergoes the same standard-first scrutiny and extensibility level review."
            ),
        },
    ],
    "1.8": [
        {
            "difficulty": "Foundation",
            "question": (
                "A consulting team supporting an S/4HANA Cloud Private Edition client needs a repeatable, vendor-backed framework to evaluate incoming business extension requests, select appropriate extension styles and technologies, and present defensible architectural justifications to the client's Enterprise Architecture Board. "
                "Which official SAP methodology is purpose-built to guide organizations from extension strategy through target extension architecture?"
            ),
            "options": {
                "A": "SAP Software Logistics Toolset (SL Toolset) System Conversion and Upgrade Execution Methodology.",
                "B": "SAP Application Extension Methodology (including version 2.4 updates for clean core and SAP BTP).",
                "C": "SAP Database Migration Option (DMO) Benchmarking and HANA Sizing Verification Guide.",
                "D": "SAP Classical ABAP Runtime Performance Tuning and SQL Trace Checklist (SE30/SAT/ST05).",
            },
            "correct": "B",
            "explanation": (
                "The SAP Application Extension Methodology provides a structured, technology-agnostic framework for assessing extension strategy, mapping requirements to extension styles and SAP technologies, and establishing a repeatable organization-specific extension architecture and governance model."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An enterprise architect is introducing the SAP Application Extension Methodology to a client's newly formed SAP Center of Excellence (CoE). "
                "The CoE lead asks what the three structured phases of the SAP Application Extension Methodology are so they can plan workshops accordingly. "
                "Which sequence accurately describes the three phases of the methodology?"
            ),
            "options": {
                "A": "Phase 1: Write ABAP Cloud Code -> Phase 2: Transport to Production -> Phase 3: Run ATC Clean Core Scans.",
                "B": "Phase 1: Provision BTP Subaccounts -> Phase 2: Install Cloud Connector -> Phase 3: Configure Principal Propagation.",
                "C": "Phase 1: Export ECC Z-Programs -> Phase 2: Clone into S/4HANA -> Phase 3: Document Permanent Exemptions.",
                "D": "Phase 1: Assess Extension Strategy -> Phase 2: Assess Extension Technology -> Phase 3: Define Organization-Specific Target Solution.",
            },
            "correct": "D",
            "explanation": (
                "SAP Application Extension Methodology follows three logical phases: (1) Assess Extension Strategy (guiding principles, governance, extension domains), (2) Assess Extension Technology (mapping extension use-case patterns/styles to candidate SAP technologies), and (3) Define Organization-Specific Target Solution (tailored decision tree, blueprint, and board governance)."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "During Phase 1 (Assess Extension Strategy) of applying the SAP Application Extension Methodology at an energy company, an enthusiastic developer starts debating whether to use Node.js CAP versus Java CAP versus RAP before any strategic principles have been agreed. "
                "Why does the methodology deliberately defer concrete runtime/technology debates until Phase 2?"
            ),
            "options": {
                "A": "Phase 1 first sets guardrails—clean core principles, extension domains, skills, and governance roles—so Phase 2 picks tools objectively.",
                "B": "Phase 1 is exclusively a commercial license negotiation with SAP sales representatives before technical architects join the project.",
                "C": "The SAP Application Extension Methodology intentionally avoids ever recommending concrete programming languages or SAP BTP services.",
                "D": "Phase 2 automatically eliminates all SAP BTP runtimes and routes every customer requirement onto on-stack ABAP Cloud packages.",
            },
            "correct": "A",
            "explanation": (
                "Jumping straight to tool selection leads to inconsistent, developer-preference-driven architectures. "
                "Establishing strategic principles, clean core boundaries, team skill realities, and governance roles in Phase 1 ensures technology decisions in Phase 2 remain objective and aligned with enterprise goals."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "In Phase 2 of the SAP Application Extension Methodology, architects classify business requirements into technology-agnostic 'extension use-case patterns' (or extension styles) before mapping them to specific SAP tools. "
                "Which example accurately reflects a technology-agnostic extension use-case pattern rather than a specific product?"
            ),
            "options": {
                "A": "SAP Business Application Studio running inside an SAP BTP Cloud Foundry trial subaccount.",
                "B": "Released ABAP Cloud class `CL_BALI_LOG` invoked inside S/4HANA Cloud Private Edition 2023.",
                "C": "Process Automation / Workflow Extension, Custom User Experience / Portal, or Core Data & Business Logic Extension.",
                "D": "SAP HANA Cloud 64 GB in-memory database instance provisioned in hyperscaler region `eu10`.",
            },
            "correct": "C",
            "explanation": (
                "The methodology decouples 'what kind of extension capability is required' (such as Process Automation/Workflow, Custom UX/Portal, Integration, Data/Analytics, or Core Business Logic) from concrete products. "
                "This keeps architectural classification stable even as individual SAP services evolve."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A client's Enterprise Architecture Board complains that every project team submits extension designs in a different format—one uses CAP for a simple approval form, another uses ABAP for an external vendor portal, and a third uses SAP Build Process Automation for heavy database joins. "
                "What primary deliverable from Phase 3 of the SAP Application Extension Methodology directly resolves this inconsistency across projects?"
            ),
            "options": {
                "A": "A mandatory single-language policy requiring every project team to implement all UIs, workflows, and batch jobs strictly in Java.",
                "B": "A landscape decommissioning script that removes all SAP BTP subaccounts so only classic S/4HANA ABAP remains available to teams.",
                "C": "An exhaustive spreadsheet cataloging every classic ECC 6.0 transaction code sorted alphabetically by functional S/4HANA module.",
                "D": "An organization-specific Extension Target Architecture and Decision Tree/Matrix mapping use-case patterns to approved SAP technologies.",
            },
            "correct": "D",
            "explanation": (
                "Phase 3 produces a tailored, organization-specific Extension Target Architecture and Decision Tree/Matrix (plus reference architectures and governance gates). "
                "This gives every delivery squad and architecture board a consistent, repeatable standard for matching use cases to approved technologies."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An enterprise architect updating the company's extension blueprint reviews SAP Application Extension Methodology version 2.4. "
                "Compared to legacy ad-hoc SAP extension approaches, how does version 2.4 align the methodology with SAP's modern clean core and extensibility portfolio?"
            ),
            "options": {
                "A": "Version 2.4 removes all SAP S/4HANA on-stack options and evaluates exclusively third-party hyperscaler serverless function runtimes.",
                "B": "Version 2.4 aligns clean core with on-stack ABAP Cloud/Key User and side-by-side BTP (CAP, SAP Build, Steampunk, AI) plus templates.",
                "C": "Version 2.4 recommends classic core modifications and implicit enhancements as the default architecture pattern for Private Edition.",
                "D": "Version 2.4 replaces SAP Integration Suite with custom point-to-point RFC function modules between S/4HANA and external systems.",
            },
            "correct": "B",
            "explanation": (
                "SAP Application Extension Methodology v2.4 incorporates SAP's modern clean core strategy and updated BTP/S/4HANA extensibility options—covering Key User, On-Stack ABAP Cloud, Side-by-Side BTP (CAP, SAP Build, BTP ABAP Environment), and structured decision templates."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "Using the SAP Application Extension Methodology, an architect assesses an incoming requirement: 'Automate multi-step capital expenditure approval involving managers who do not hold S/4HANA named-user accounts, integrating with Microsoft Teams and triggering a released S/4HANA API upon final sign-off.' "
                "Which combination of extension domain/style and candidate technology best matches this requirement?"
            ),
            "options": {
                "A": "On-stack core database extension implemented via classic ABAP SM30 table maintenance and manual SAP GUI inbox notifications.",
                "B": "Key User UI Adaptation implemented solely by reordering approval fields on a standard S/4HANA Fiori Purchase Order screen.",
                "C": "Side-by-side Process Automation / Workflow extension using SAP Build Process Automation calling released S/4HANA APIs via BTP.",
                "D": "Classic core ERP modification placed directly inside the standard S/4HANA purchase requisition save user exit in SE38.",
            },
            "correct": "C",
            "explanation": (
                "Cross-channel approval workflows involving non-ERP users and external collaboration tools like Microsoft Teams map directly to the side-by-side Process Automation / Workflow extension pattern. "
                "SAP Build Process Automation on BTP fulfills this cleanly while updating S/4HANA through released APIs."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "Two enterprises both adopt the SAP Application Extension Methodology for their S/4HANA Cloud Private Edition landscapes. "
                "Company X has 35 senior ABAP engineers and zero Node.js developers; Company Y has a large cloud-native JavaScript/TypeScript engineering organization and minimal ABAP staff. "
                "When both companies evaluate a decoupled side-by-side web application in Phase 2/Phase 3, why might their resulting organization-specific target solutions legitimately differ?"
            ),
            "options": {
                "A": "The methodology factors in skills, BTP entitlements, and operations—so Company X may pick BTP ABAP Environment while Company Y picks CAP.",
                "B": "The methodology defines no architectural standards and encourages every developer to pick a different runtime per individual ticket.",
                "C": "Company X is contractually barred from provisioning SAP BTP runtimes, whereas Company Y is barred from writing any ABAP Cloud code.",
                "D": "SAP Application Extension Methodology applies strictly to organizations employing more than 50 full-stack Java developers on BTP.",
            },
            "correct": "A",
            "explanation": (
                "A strength of the SAP Application Extension Methodology is that Phase 3 tailors the target solution to each organization's real constraints—including workforce skills, licensing, security posture, and operations—while still enforcing universal clean core compliance."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "During an architecture board review, a solution architect presents a new custom extension proposal using the SAP Application Extension Methodology template. "
                "Besides naming the chosen SAP runtime (e.g., on-stack ABAP Cloud vs CAP on Cloud Foundry), which critical architectural factors must the methodology assessment explicitly document to justify the decision?"
            ),
            "options": {
                "A": "Only the assigned developer's preferred Eclipse IDE color theme and rough estimated lines of custom ABAP or JavaScript code.",
                "B": "Data/transactional coupling, user personas/SSO, API/event availability, independent scaling, security/residency, and clean-core level.",
                "C": "Only the historical count of custom Z-tables and Z-reports that existed in the company's legacy ECC 6.0 system back in 2010.",
                "D": "Only the hourly billing rate of the SAP Basis administrator supporting the development and sandbox Private Edition tenants.",
            },
            "correct": "B",
            "explanation": (
                "The methodology evaluates concrete architectural drivers—transactional coupling, data volume/proximity, user groups/identities, API/event availability, independent scaling, security/residency, and clean core level—so board approvals rest on transparent, auditable engineering trade-offs."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An enterprise architect is facilitating Phase 2 of the SAP Application Extension Methodology for a RISE with SAP Private Edition client in the oil and gas sector. "
                "The client asks how to systematically classify a complex new capability—an AI-assisted contract clause analyzer that extracts payment terms from uploaded PDFs, flags risk deviations, and creates draft contracts in S/4HANA—when no single extension category covers everything. "
                "How does the methodology handle composite requirements that span multiple extension domains?"
            ),
            "options": {
                "A": "Force the entire PDF parsing, LLM inference, and contract creation workload into one on-stack ABAP class for simplicity.",
                "B": "Reject any business initiative that touches more than one extension domain as structurally incompatible with SAP BTP architecture.",
                "C": "Decompose into modular building blocks—AI (Generative AI Hub), side-by-side UX/orchestration (CAP/Build), and ERP via released APIs.",
                "D": "Bypass Phase 2 technology assessment entirely and route the composite initiative straight into Key User Custom Fields.",
            },
            "correct": "C",
            "explanation": (
                "Real-world enterprise scenarios frequently combine UX, AI, workflow, integration, and ERP persistence. "
                "The SAP Application Extension Methodology breaks composite initiatives into modular extension building blocks so each layer sits in the optimal runtime connected through clean released APIs."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A global company's SAP CoE completed Phases 1–3 of the SAP Application Extension Methodology two years ago, producing a clean Extension Decision Tree. "
                "Since then, SAP introduced Clean Core Levels A-D (Aug 2025), expanded on-stack ABAP Cloud APIs in S/4HANA Private Edition, deprecated standalone SAP Build Apps in favor of unified SAP Build, and added Generative AI Hub capabilities. "
                "How should the CoE maintain its Extension Target Solution over time?"
            ),
            "options": {
                "A": "Treat the Decision Tree and Target Solution as living CoE artifacts reviewed periodically to retire deprecated tools and add new services.",
                "B": "Freeze the two-year-old decision tree permanently so project squads continue building new extensions on deprecated tools for consistency.",
                "C": "Archive and abandon the extension methodology entirely once the initial Enterprise Architecture Blueprint PDF receives CIO sign-off.",
                "D": "Rewrite every working Level A production extension from scratch every six months whenever SAP publishes an updated roadmap blog.",
            },
            "correct": "A",
            "explanation": (
                "SAP's BTP and S/4HANA extensibility capabilities evolve rapidly. "
                "Treating the organization's Extension Decision Tree and Technology Catalog as living CoE artifacts ensures new projects adopt current strategic services while avoiding deprecated tools—without needlessly rewriting stable Level A production apps."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A consulting partner is defending an architecture recommendation to a skeptical client Architecture Review Board that prefers keeping everything inside classic S/4HANA ABAP because 'we already pay for S/4HANA hardware, why add BTP governance?' "
                "Using the SAP Application Extension Methodology's evaluation dimensions, which balanced rationale best convinces the board without pushing an ideological 'BTP-for-everything' stance?"
            ),
            "options": {
                "A": "Claim that on-stack ABAP Cloud is prohibited under RISE with SAP Private Edition contracts so SAP BTP is the only compliant runtime.",
                "B": "Concede to the board and host all external partner portals, AI workloads, and third-party workflows inside classic ABAP Dynpro screens.",
                "C": "Propose deciding each extension purely by which development team has free sprint capacity that week regardless of architectural fit.",
                "D": "Use the decision matrix: keep tightly coupled ERP logic on-stack in ABAP Cloud, while placing external portals, multi-ERP, and AI on BTP.",
            },
            "correct": "D",
            "explanation": (
                "Credible architecture boards reject dogmatic one-size-fits-all pitches. "
                "Using the SAP Application Extension Methodology to pragmatically match tightly coupled ERP logic to on-stack ABAP Cloud and decoupled/external/AI workloads to SAP BTP demonstrates balanced TCO discipline and clean core rigor."
            ),
        },
    ],
    "2.1": [
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP team transitioning from ECC 6.0 to RISE with SAP S/4HANA Cloud Private Edition 2023 is starting its first clean-core Level A development package. "
                "Several veteran developers open SAP GUI transactions SE80, SE38, and SE11 to create the new classes, reports, and database tables, expecting to check clean-core compliance later. "
                "Which set of core rules actually defines the ABAP Cloud development model?"
            ),
            "options": {
                "A": "ABAP for Cloud Development language version, released APIs only, Eclipse ADT tooling, CDS view entities, and RAP transactional apps.",
                "B": "Classic Standard ABAP reports in SE38 with ALV grids plus an `ABAP_CLOUD` comment header on line 1 enabling direct SAP table reads.",
                "C": "Developing exclusively inside SAP Business Application Studio in JavaScript and compiling code automatically into ABAP function groups.",
                "D": "Creating database tables and classic Dynpro screens in SE80 while limiting Eclipse ADT strictly to editing analytical CDS views.",
            },
            "correct": "A",
            "explanation": (
                "The ABAP Cloud development model enforces four foundational pillars: the 'ABAP for Cloud Development' language version, exclusive consumption of released SAP APIs, development strictly in Eclipse ADT (not SE80/SE38), and modern CDS + RAP architecture."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A technical lead is recruiting and upskilling ABAP developers for an S/4HANA Cloud Private Edition and BTP project and wants team members to earn the official SAP ABAP Cloud backend certification (`C_ABAPD`). "
                "One developer buys an outdated exam prep guide promising 80 multiple-choice questions with a 65% passing score and mentions the old 'Acquire Core ABAP Skills' journey. "
                "Based on SAP's current certification format for `C_ABAPD` (Beta Version) and learning path, what should the lead clarify?"
            ),
            "options": {
                "A": "`C_ABAPD` was permanently retired and replaced by a classic SAP GUI SE80 workbench certification featuring 120 multiple-choice questions.",
                "B": "`C_ABAPD` requires no hands-on ADT coding and evaluates exclusively SAP BTP Cockpit global account and entitlement administration.",
                "C": "`C_ABAPD` still follows the 80-question / 65% multiple-choice format, so candidates can skip hands-on RAP and Eclipse ADT practice.",
                "D": "Use 'Acquiring Core ABAP Skills'; `C_ABAPD` (Beta Version) is now a 3-hour system-based practical assessment with a 67% pass score.",
            },
            "correct": "D",
            "explanation": (
                "SAP transitioned `C_ABAPD` (SAP Certified - Backend Developer - ABAP Cloud, Beta Version) from the legacy 80-question / 65% multiple-choice test to a 3-hour hands-on, system-based practical assessment requiring a 67% pass score. "
                "Candidates should prepare via the updated 'Acquiring Core ABAP Skills' learning journey and real ADT/RAP coding practice."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An enterprise runs both S/4HANA Cloud Private Edition (2023) for its core energy ERP and SAP BTP ABAP Environment ('Steampunk') for a decoupled regional supplier collaboration hub, and may later acquire a subsidiary on S/4HANA Cloud Public Edition. "
                "The CIO asks whether ABAP engineers must learn three completely different ABAP programming models across those three landscapes. "
                "How does the ABAP Cloud development model address consistency across these environments?"
            ),
            "options": {
                "A": "Each environment enforces an incompatible ABAP language dialect, requiring companies to staff three separate ABAP development squads.",
                "B": "ABAP Cloud provides one unified model (language version, ADT, CDS, RAP, released APIs) across BTP ABAP, Public Cloud, and Private Edition.",
                "C": "ABAP Cloud operates exclusively on SAP BTP ABAP Environment and cannot be activated on-stack inside S/4HANA Cloud Private Edition.",
                "D": "On-stack Private Edition uses ABAP Cloud strictly for background batch jobs while Public Cloud uses it strictly for Adobe print forms.",
            },
            "correct": "B",
            "explanation": (
                "A core design goal of ABAP Cloud is skill and architecture portability: developers apply the exact same language version, ADT workflows, CDS modeling, RAP patterns, and released-API discipline whether building side-by-side on BTP ABAP Environment or on-stack in S/4HANA Public or Private Edition."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A developer creates a new class inside an ABAP Cloud package (ABAP Language Version 5: 'ABAP for Cloud Development') in S/4HANA Cloud Private Edition and attempts to write `SELECT * FROM mara INTO TABLE @DATA(lt_mara)` and call `CL_SALV_TABLE=>FACTORY` to display a classic ALV grid. "
                "Before the developer even runs ATC, Eclipse ADT immediately refuses to activate the class with syntax errors. "
                "Why does activation fail immediately?"
            ),
            "options": {
                "A": "Because Eclipse ADT dropped its active RFC connection to the S/4HANA HANA database layer during background syntax verification.",
                "B": "Because ABAP SQL `SELECT` statements are completely prohibited in ABAP Cloud and every data read must use outbound HTTP OData calls.",
                "C": "Because Language Version 5 enforces released APIs only and blocks unreleased tables (`MARA`) and classic UIs (`CL_SALV_TABLE`) at compile time.",
                "D": "Because ABAP for Cloud Development classes do not support modern inline `DATA(...)` variable declarations inside method implementations.",
            },
            "correct": "C",
            "explanation": (
                "ABAP for Cloud Development (Language Version 5) is enforced directly by the ABAP compiler and syntax check in ADT. "
                "It blocks calls to unreleased SAP objects (such as raw table `MARA`), classic UI frameworks (Dynpro, Web Dynpro, classic ALV), and obsolete ABAP statements before code can even be activated."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "In an S/4HANA Cloud Private Edition 2023 system, a lead architect wants to guarantee that all new extensions developed for a downstream retail project strictly obey ABAP Cloud rules while existing legacy IS-Oil programs continue running without disruption in their original packages. "
                "How are ABAP Cloud and Classic Standard ABAP cleanly separated inside the same Private Edition system?"
            ),
            "options": {
                "A": "By provisioning a second isolated SAP HANA database container dedicated exclusively to ABAP Cloud packages and custom RAP tables.",
                "B": "By activating a global kernel profile parameter that automatically switches all 10,000 legacy ECC programs to Language Version 5 at once.",
                "C": "By placing new build in dedicated Software Components/Packages set to ABAP for Cloud Development while legacy stays in Standard ABAP.",
                "D": "By naming ABAP Cloud classes starting with `YCL_` and classic classes starting with `ZCL_`, since the compiler reads the prefix.",
            },
            "correct": "C",
            "explanation": (
                "In S/4HANA Cloud Private Edition, the ABAP language version is assigned at the package/software component (and object) level. "
                "Creating dedicated ABAP Cloud packages lets new Level A code benefit from strict compiler enforcement while legacy Standard ABAP code continues operating smoothly during phased remediation."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An ABAP developer writing a new class in ABAP for Cloud Development wants to test quick console output during prototyping, since classic `WRITE` statements and `SE38` executable reports (`REPORT z_test.`) are not permitted in ABAP Cloud. "
                "What standard ABAP Cloud interface and ADT workflow replaces classic `REPORT` + `WRITE` for quick executable test runs?"
            ),
            "options": {
                "A": "Implement `IF_OO_ADT_CLASSRUN` (`main` method calling `out->write( ... )`) in a global class and run it as an ABAP Console app (`F9`).",
                "B": "Create a classic SAP GUI dialog module pool screen in transaction SE51 and assign a custom transaction code in transaction SE93.",
                "C": "Insert diagnostic output strings directly into standard SAP message table `T100` using native HANA SQL inside a CDS table function.",
                "D": "Invoke classic dialog function module `POPUP_TO_INFORM` from inside a CDS view entity or RAP behavior implementation handler.",
            },
            "correct": "A",
            "explanation": (
                "ABAP Cloud eliminates classic `REPORT` programs and `WRITE` lists. "
                "For lightweight executable runs and developer diagnostics in ADT, classes implement the released `IF_OO_ADT_CLASSRUN` interface and output results to the ADT Console via `out->write( )`."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "During code review of a newly built ABAP Cloud utility class, a developer asks why classic statements like `CALL TRANSACTION`, `SUBMIT`, `TABLES`, `OCCURS`, and `PERFORM ... IN PROGRAM` are rejected by the ABAP for Cloud Development compiler. "
                "What architectural principle drives the removal of these classic statements in ABAP Cloud?"
            ),
            "options": {
                "A": "They were stripped out primarily to shrink the binary download footprint of the Eclipse ADT plugin installer on developer laptops.",
                "B": "SAP intends to deprecate SQL database access inside ABAP entirely in favor of JSON flat-file storage on SAP BTP Object Store.",
                "C": "They are blocked strictly in non-production development clients and automatically become permitted once transported into production.",
                "D": "They introduce stateful GUI dependencies, global-memory side effects, or unchecked cross-program coupling incompatible with cloud-ready OO.",
            },
            "correct": "D",
            "explanation": (
                "ABAP Cloud strips away obsolete procedural constructs, stateful GUI session triggers (`CALL TRANSACTION`, `SUBMIT`), and brittle cross-program internals (`PERFORM IN PROGRAM`) to enforce clean, stateless, object-oriented, cloud-ready architecture backed strictly by released APIs."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A developer building an ABAP Cloud service needs to read the current system date, current timestamp, and current logged-in user ID, and tries to access classic system fields `SY-DATUM`, `SY-UZEIT`, and `SY-UNAME` directly. "
                "In strict ABAP Cloud coding (and per SAP's ABAP for Cloud Development cheat sheet), what released context API replaces direct reliance on classic `SY-*` system fields for cleaner, testable, cloud-compliant code?"
            ),
            "options": {
                "A": "Running direct Open SQL `SELECT` queries against standard basis tables `USR02` and `TTZZ` inside every business logic method.",
                "B": "`CL_ABAP_CONTEXT_INFO` (plus `UTCLONG` / `XCO_CP=>SY`), providing released, cloud-safe access to user technical name, date, and time.",
                "C": "Calling classic function module `GET_SYSTEM_TIMEZONE_AND_USER` synchronously over RFC destination `NONE` in every request.",
                "D": "Hardcoding the current timezone, system date offset, and technical user ID inside a classic `TVARVC` parameter table entry.",
            },
            "correct": "B",
            "explanation": (
                "In ABAP Cloud, `CL_ABAP_CONTEXT_INFO` (alongside modern `UTCLONG` timestamps and XCO libraries where available) is the released API for reading user technical names, system dates/times, and timezone context cleanly without relying on legacy `SY-*` globals."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An enterprise migrating from ECC to S/4HANA Cloud Private Edition asks whether adopting ABAP Cloud means giving up automated developer unit testing and test-driven development, or whether ABAP Cloud enhances testability. "
                "How does ABAP Cloud support automated unit testing in Eclipse ADT?"
            ),
            "options": {
                "A": "ABAP Cloud supports ABAP Unit (`FOR TESTING`) plus released SQL (`CL_OSQL_TEST_ENVIRONMENT`) and CDS (`CL_CDS_TEST_ENVIRONMENT`) test doubles.",
                "B": "ABAP Unit test classes are disabled in Language Version 5, requiring QA teams to run all regression checks manually via Fiori Launchpad.",
                "C": "Automated ABAP Unit suites can be executed solely inside classic SAP GUI transaction SE24 and cannot run or report coverage in ADT.",
                "D": "ABAP Cloud mandates authoring all backend unit tests in external Python scripts connected directly to SAP HANA via ODBC drivers.",
            },
            "correct": "A",
            "explanation": (
                "ABAP Cloud emphasizes high engineering quality through ABAP Unit and released test-double frameworks (`CL_OSQL_TEST_ENVIRONMENT`, `CL_CDS_TEST_ENVIRONMENT`, ABAP Test Doubles), enabling fast, deterministic unit tests directly in ADT and CI pipelines."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A development team in S/4HANA Cloud Private Edition 2023 builds a new ABAP Cloud package (`Z_OIL_CLOUD`, Language Version 5) and needs to invoke one legacy Level B classic BAPI that has no released C1 successor yet. "
                "Because Language Version 5 forbids calling the classic BAPI directly, how does the ABAP Cloud governance model in Private Edition allow exposing a custom wrapper to `Z_OIL_CLOUD` safely?"
            ),
            "options": {
                "A": "Switch the entire `Z_OIL_CLOUD` package back to Standard ABAP so every developer can freely call any classic function module anywhere.",
                "B": "Clone the standard SAP BAPI source code into a brand-new `Z_` function module created directly inside the `Z_OIL_CLOUD` package.",
                "C": "Create a thin wrapper class in a separate Standard ABAP package wrapping the Level B BAPI and release that wrapper with `C1` API state.",
                "D": "Invoke the classic BAPI using a dynamic `CALL FUNCTION (lv_name)` variable inside `Z_OIL_CLOUD` to bypass static ADT compiler checks.",
            },
            "correct": "C",
            "explanation": (
                "In Private Edition (the RAP640 / embedded Steampunk mitigation pattern), a thin wrapper resides in a dedicated Standard ABAP package, encapsulates the Level B classic API, and is explicitly released with API state `C1` for ABAP Cloud consumption. "
                "Dynamic `CALL FUNCTION` workarounds are blocked/flagged and violate clean core governance."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A senior developer is converting an old ECC ABAP batch calculation into an ABAP Cloud class and notices that classic `CLASS-DATA` static mutable attributes and `EXPORT ... TO MEMORY ID` were previously used to pass intermediate state between two unrelated programs. "
                "Why are ABAP Memory (`EXPORT`/`IMPORT TO MEMORY ID`) and mutable global state strongly discouraged or blocked in ABAP Cloud and RAP?"
            ),
            "options": {
                "A": "Because ABAP for Cloud Development removes support for internal tables, structured data types, and object references in heap memory.",
                "B": "Because cloud-ready OData/RAP calls are stateless across work processes; session memory breaks transactional isolation and testability.",
                "C": "Because `EXPORT TO MEMORY ID` automatically serializes unencrypted user credentials directly into the browser `localStorage` cache.",
                "D": "Because S/4HANA Cloud Private Edition restricts the application server to one active user session whenever ABAP Cloud is enabled.",
            },
            "correct": "B",
            "explanation": (
                "ABAP Cloud and RAP execute over stateless HTTP/OData interactions and clean transactional phases. "
                "ABAP Memory (`EXPORT/IMPORT`) is unsupported in ABAP for Cloud Development; state must be passed explicitly via typed method parameters, RAP transactional buffers, or persisted draft/database entities."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An architect preparing a team of eight ABAP developers for the practical `C_ABAPD` (Beta Version) exam and upcoming S/4HANA Private Edition RAP sprints wants to design a realistic 3-hour internal mock assessment. "
                "Which set of hands-on tasks most faithfully mirrors the actual skills verified by the ABAP Cloud development model and `C_ABAPD`?"
            ),
            "options": {
                "A": "Building a classic SE11 `SM30` table maintenance dialog, coding a Dynpro screen in SE51, and recording a BDC batch script for `VA01`.",
                "B": "Installing SAP Cloud Connector shadow instances, configuring IAS SAML 2.0 corporate trust, and sizing Kyma Kubernetes worker nodes.",
                "C": "Adding an implicit enhancement inside SAP standard include `MV45AFZZ` and extending standard table `VBAK` directly via transaction SE14.",
                "D": "Modeling DDIC/CDS view entities in ADT, building a RAP BO (BDEF, EML, validations, actions), consuming `I_*` APIs, and binding OData V4.",
            },
            "correct": "D",
            "explanation": (
                "The ABAP Cloud model and the hands-on `C_ABAPD` practical assessment center on end-to-end ADT engineering: DDIC + CDS view entities, consuming released SAP APIs, RAP behavior definitions and implementations (BDEF, EML, validations, determinations, actions), OData service exposure, and ABAP Unit verification."
            ),
        },
    ],
    "2.2": [
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP developer starting a new data model in S/4HANA Cloud Private Edition 2023 opens Eclipse ADT and sees two templates in the wizard: classic DDIC-based CDS View (`DEFINE VIEW` with `@AbapCatalog.sqlViewName`) and CDS View Entity (`DEFINE VIEW ENTITY`). "
                "The developer used `DEFINE VIEW` on an older S/4HANA 1909 project and asks which syntax must be used in ABAP Cloud. "
                "Why are CDS View Entities (`DEFINE VIEW ENTITY`) the mandatory modern standard over classic DDIC-based CDS views?"
            ),
            "options": {
                "A": "CDS View Entities automatically generate classic SE11 transparent tables so SE16N business users can edit underlying records directly.",
                "B": "Classic DDIC-based CDS views run faster on SAP HANA, whereas CDS View Entities exist solely to format classic SAP GUI ALV grid lists.",
                "C": "CDS View Entities drop the obsolete DDIC SQL view (`@AbapCatalog.sqlViewName`), activate faster, enforce stricter checks, and power RAP.",
                "D": "CDS View Entities automatically disable DCL authorization checks at runtime so every analytical query runs with full data visibility.",
            },
            "correct": "C",
            "explanation": (
                "CDS View Entities (`DEFINE VIEW ENTITY`) supersede classic DDIC-based CDS views (`DEFINE VIEW`) which are obsolete in ABAP Cloud. "
                "They remove the redundant DDIC SQL view object, simplify lifecycle and activation, enforce stricter type/annotation checks, and serve as the foundation for RAP and embedded analytics."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A developer building a custom Fuel Delivery Overview app in ABAP Cloud needs material descriptions, base units of measure, and plant details alongside custom delivery records. "
                "In ECC, the developer used to join tables `MARA`, `MAKT`, and `T001W` directly in an ABAP report. "
                "In ABAP Cloud CDS modeling, what is the clean-core Level A way to bring in this standard SAP master data?"
            ),
            "options": {
                "A": "Associate or join against SAP's `C1`-released `I_*` interface CDS view entities (e.g., `I_Product`, `I_ProductText`, and `I_Plant`).",
                "B": "Write a direct SQL `INNER JOIN` targeting raw physical transparent tables `MARA`, `MAKT`, and `T001W` inside the custom CDS view entity.",
                "C": "Replicate all rows from `MARA` and `MAKT` into custom `Z_MARA` mirror tables every night using a scheduled background ABAP job.",
                "D": "Invoke classic function module `MATERIAL_READ` inside a CDS `SELECT` field expression for every fuel delivery line item returned.",
            },
            "correct": "A",
            "explanation": (
                "In ABAP Cloud, raw SAP standard tables like `MARA` and `MAKT` are not released for direct access. "
                "Instead, developers model CDS views by associating or joining against `C1`-released SAP interface views (`I_Product`, `I_Plant`, etc.), ensuring upgrade stability, standardized semantics, and built-in authorization support."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A data modeler is designing a CDS View Entity `ZI_FuelOrder` that links to `I_Customer` via `association [0..1] to I_Customer as _Customer on $projection.CustomerID = _Customer.Customer`. "
                "A colleague argues that defining an association is identical in performance to writing an explicit `LEFT OUTER JOIN` right in the `FROM` clause. "
                "How does a CDS association behave differently from an explicit SQL `LEFT OUTER JOIN` at runtime?"
            ),
            "options": {
                "A": "Associations execute a nested ABAP `LOOP AT` on the application server after transferring both unjoined tables out of SAP HANA.",
                "B": "Associations are lazy ('join-on-demand'): HANA converts them into SQL joins only when a consumer projects a path field or navigates OData.",
                "C": "Associations materialize a permanent physical copy of the joined target table inside the SAP HANA schema upon CDS view activation.",
                "D": "Associations cannot be exposed to OData V4 services and function exclusively when queried from classic SE38 executable reports.",
            },
            "correct": "B",
            "explanation": (
                "CDS associations represent semantic relationships that are translated into SQL joins only on demand when a consuming query accesses a target field via a path expression (or follows an OData `$expand`/navigation). "
                "If a consumer does not request `_Customer` fields, no join to `I_Customer` is executed—saving database overhead."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP team is building a CDS consumption view `ZC_TerminalShipment` that will power an SAP Fiori elements List Report and Object Page. "
                "One developer puts 180 lines of `@UI.lineItem`, `@UI.selectionField`, `@UI.identification`, and `@UI.facet` annotations directly inside the CDS view entity definition, making the data model hard to read and requiring data-model reactivation for every minor UI label tweak. "
                "What CDS modeling best practice cleanly separates UI presentation annotations from the core data model?"
            ),
            "options": {
                "A": "Move all `@UI.*` presentation annotations into a custom `TVARVC` database table and parse them dynamically in browser JavaScript.",
                "B": "Hardcode column widths, labels, and facets inside a classic ABAP function group instead of using declarative CDS UI annotations.",
                "C": "Remove all UI annotations from the backend completely and ask end users to manually personalize every Fiori table column on first login.",
                "D": "Set `@Metadata.allowExtensions: true` on the consumption view and place all `@UI.*` annotations in a CDS Metadata Extension (`ANNOTATE VIEW`).",
            },
            "correct": "D",
            "explanation": (
                "CDS Metadata Extensions (`ANNOTATE VIEW` with `@Metadata.layer`) separate UI presentation annotations from the underlying CDS view entity definition. "
                "This keeps data models clean, allows parallel UI and backend work, and enables layered extension without modifying the core CDS view."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A legacy ECC inventory valuation report executes `SELECT *` on 2 million material document rows, transfers all columns across the network to the ABAP application server, loops over them to sum values by plant, converts foreign currencies with a function module inside the loop, and filters out zero-balance plants. "
                "The developer is redesigning this report as a clean-core ABAP Cloud CDS data model on S/4HANA Private Edition. "
                "How does CDS code pushdown transform this architecture?"
            ),
            "options": {
                "A": "It runs the identical `LOOP AT` summation inside an ABAP Cloud class while raising the application server extended memory quota.",
                "B": "It pushes `WHERE` filters, `SUM`/`GROUP BY`, `CASE`, and `currency_conversion( )` into SAP HANA so only compact aggregated rows return.",
                "C": "It exports all 2 million raw material document rows as JSON to a Node.js CAP service on BTP so JavaScript aggregates them in memory.",
                "D": "It turns off SAP HANA columnar table compression so row-by-row ABAP loops consume fewer CPU cycles on the application server.",
            },
            "correct": "B",
            "explanation": (
                "Code pushdown is a core principle of SAP HANA and CDS modeling: pushing joins, filters, aggregations, expressions, and currency/unit conversions into the HANA database engine avoids transferring millions of unnecessary rows to the ABAP layer and dramatically improves throughput."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "While building a CDS View Entity `ZI_TankInspection` containing an amount field `InspectionCost` and currency field `CurrencyCode`, as well as a quantity field `FuelVolume` and unit field `VolumeUnit`, ADT raises syntax warnings/errors about missing reference fields. "
                "Which CDS annotations are required to link currency amounts and quantities to their respective reference units for proper Fiori formatting and OData metadata?"
            ),
            "options": {
                "A": "`@UI.hidden: true` on the currency key field and `@EndUserText.label` on the numeric amount and quantity columns.",
                "B": "`@AbapCatalog.buffering.status: #ACTIVE` on both the currency amount and physical quantity fields in the CDS entity.",
                "C": "`@Semantics.amount.currencyCode: 'CurrencyCode'` on the amount field and `@Semantics.quantity.unitOfMeasure: 'VolumeUnit'` on the quantity.",
                "D": "`@ObjectModel.usageType.sizeCategory: #XL` on the currency key and unit-of-measure fields inside the CDS header section.",
            },
            "correct": "C",
            "explanation": (
                "CDS view entities enforce semantic consistency for currency and quantity fields: every `CURR` field must reference its `CUKY` field via `@Semantics.amount.currencyCode`, and every `QUAN` field must reference its `UNIT` field via `@Semantics.quantity.unitOfMeasure`. "
                "Fiori elements and OData rely on these annotations for accurate decimal scaling and unit rendering."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A developer exposes a custom CDS View Entity `ZC_ContractMargin` via OData V4 to a Fiori elements analytical app. "
                "During security testing, an auditor discovers that a user restricted to Plant `1000` in their PFCG role can see confidential contract margins from Plant `2000` and Plant `3000`. "
                "Inspecting the CDS view, the security architect sees `@AccessControl.authorizationCheck: #NOT_REQUIRED` and no Data Control Language (DCL) object. "
                "How should row-level authorization be properly enforced for this CDS View Entity?"
            ),
            "options": {
                "A": "Set `@AccessControl.authorizationCheck: #CHECK` and create a DCL (`DEFINE ROLE`) using `aspect pfcg_auth(...)` or inheriting conditions.",
                "B": "Remove the OData service binding and instruct business users to filter by their own assigned plant voluntarily in the Fiori search bar.",
                "C": "Hardcode `WHERE Plant = '1000'` directly inside the CDS View Entity query so unauthorized plants never appear in the database view.",
                "D": "Set `@AccessControl.authorizationCheck: #NOT_ALLOWED` so the ABAP kernel automatically invokes `AUTHORITY-CHECK` for every column.",
            },
            "correct": "A",
            "explanation": (
                "CDS Access Control (DCL `DEFINE ROLE`) automatically injects authorization `WHERE` predicates into every database query executed through the CDS view (via OData, RAP, or ABAP SQL). "
                "Setting `@AccessControl.authorizationCheck: #CHECK` ensures ADT/ATC verifies that a DCL role governs access, using `aspect pfcg_auth` or `inheriting conditions from entity`."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A developer writes a CDS View Entity joining `ZI_OrderHeader` with a child association `_Items` declared with cardinality `[1..*]` and uses a path expression `_Items.NetAmount` directly in the select list without aggregation, even though a header can have 15 line items. "
                "ADT displays a cardinality warning and totals on the Fiori List Report appear unexpectedly inflated. "
                "Why did declaring the right cardinality and understanding path-expression multiplicity matter here?"
            ),
            "options": {
                "A": "Association cardinality is purely documentation metadata and has zero influence on ADT warnings, result rows, or HANA join optimization.",
                "B": "Declaring `[1..*]` instructs SAP HANA to silently discard all child line items except the very first matching row per order header.",
                "C": "Using path expressions on `[1..*]` associations automatically converts the CDS view entity into a materialized transparent table.",
                "D": "Projecting a to-many path multiplies parent rows and inflates header totals; accurate cardinality warns you to aggregate or expose the child.",
            },
            "correct": "D",
            "explanation": (
                "Using a to-many (`[0..*]`, `[1..*]`) association in a projection causes row multiplication of parent rows, distorting parent-level KPIs and sums. "
                "Accurate cardinality enables ADT warnings and HANA query-optimizer join pruning (e.g., for `to-one` associations), while child details should typically be exposed via compositions/associations or aggregated in a dedicated view."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An architect designing a reusable enterprise CDS Virtual Data Model (VDM) for an energy company's S/4HANA Private Edition extensions wants to prevent Fiori apps from querying raw custom database tables directly and keep business logic reusable across both RAP transactional apps and analytical reports. "
                "Which layered CDS architecture follows SAP's VDM and ABAP Cloud best practices?"
            ),
            "options": {
                "A": "Create one monolithic CDS view per Fiori button querying raw SAP tables directly with embedded `@UI.*` presentation annotations.",
                "B": "Avoid CDS view entities completely and place separate SQL `SELECT` queries inside every Fiori elements controller or OData handler.",
                "C": "Persist every analytical report into one flat Z-table populated overnight and bind that physical table directly to an OData V2 service.",
                "D": "Layer Basic Interface Views (`ZI_*`), Composite Views (`ZI_*`) for reusable logic, and Consumption/Projection Views (`ZC_*`) with MDEs.",
            },
            "correct": "D",
            "explanation": (
                "A layered VDM (Basic Interface -> Composite Interface -> Consumption/Projection + Metadata Extension) decouples persistence from presentation. "
                "Interface views provide one reusable, semantically consistent single source of truth shared across RAP apps, analytics, and APIs."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A developer building a CDS View Entity for a Fiori elements app needs to provide an interactive F4 value help on the `TerminalID` field, showing both the terminal code and terminal description, and filtering automatically by the selected `CountryCode` field on the same screen. "
                "Which CDS annotation pattern delivers this dependent value help declaratively without writing custom UI5 JavaScript?"
            ),
            "options": {
                "A": "`@Consumption.valueHelpDefinition` pointing to `ZI_TerminalVH` with `additionalBinding` mapping `CountryCode` as a contextual filter.",
                "B": "Adding `@UI.hidden: true` to `CountryCode` and implementing a classic ABAP `AT SELECTION-SCREEN ON VALUE-REQUEST` event block.",
                "C": "Hardcoding every valid terminal and country code combination inside a nested CDS `CASE` expression directly in the consumption view.",
                "D": "Disabling OData metadata caching in Gateway and supplying users with a printed lookup list of four-character terminal codes.",
            },
            "correct": "A",
            "explanation": (
                "`@Consumption.valueHelpDefinition` with `additionalBinding` declaratively connects a CDS field to a value-help CDS entity and binds contextual fields (such as `CountryCode`) as automatic filter/in-out parameters in Fiori elements—with zero custom JavaScript."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "In a high-volume CDS analytical view `ZC_CrudeMovementKPI`, a developer notices that `SELECT` performance degrades because an association to `I_Plant` (`[0..1]`) is written without explicit `MANY TO ONE` (or `TO ONE` cardinality syntax supported in modern CDS view entities) and includes a complex `CASE` expression in the join `ON` condition. "
                "Why does modern CDS View Entity syntax (such as `association of exact one to one` / `many to one`) help SAP HANA optimize query execution?"
            ),
            "options": {
                "A": "It forces SAP HANA to disable parallel multi-core query execution so only one database thread scans the underlying table at a time.",
                "B": "It automatically converts the CDS view entity into a classic ECC cluster table cached permanently inside shared ABAP roll memory.",
                "C": "Explicit source/target cardinality guarantees no row multiplication, letting HANA's optimizer prune unused joins and skip table scans.",
                "D": "It bypasses all DCL access control predicates defined on `I_Plant` so queries return faster without evaluating PFCG plant checks.",
            },
            "correct": "C",
            "explanation": (
                "Modern CDS View Entity cardinality (`of many to one`, `of exact one to one`, etc.) communicates exact join multiplicity to SAP HANA's optimizer. "
                "When the optimizer knows a left outer join is strictly to-one and no target columns are projected or filtered, it can safely prune the join entirely for substantial performance gains."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A developer needs to build a CDS View Entity that calculates a dynamic 'Days Since Inspection' metric relative to the current date and converts a contract price to a user-specified reporting currency at query runtime. "
                "The developer considers hardcoding today's date in a background batch job that updates a Z-table daily. "
                "What native CDS View Entity capability computes both values dynamically on SAP HANA without batch update jobs?"
            ),
            "options": {
                "A": "Embedding a classic ABAP `WRITE` statement inside the CDS view entity to read `SY-DATUM` dynamically at the database engine layer.",
                "B": "CDS input parameters (with `@Environment.systemField: #SYSTEM_DATE`) plus HANA functions `dats_days_between( )` and `currency_conversion( )`.",
                "C": "Creating a native SAP HANA database trigger on the physical table that rewrites every row's day counter at midnight every night.",
                "D": "Streaming the entire unaggregated table to the Fiori browser client so JavaScript computes date differences and FX conversions locally.",
            },
            "correct": "B",
            "explanation": (
                "Parameterized CDS View Entities with `@Environment.systemField: #SYSTEM_DATE` (or `$session.system_date`) combined with HANA pushdown functions like `dats_days_between( )` and `currency_conversion( )` compute dynamic dates and exchange-rate conversions accurately in real time without batch-table maintenance."
            ),
        },
    ],
    "2.3": [
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP team on S/4HANA Cloud Private Edition 2023 needs to build two new transactional Fiori elements applications: App 1 is a greenfield 'Terminal Safety Inspection' tracker storing data in brand-new custom `Z_` tables; App 2 wraps an existing legacy IS-Oil scheduling module whose persistence and validation logic already live inside complex classic function modules and BAPIs. "
                "Which RAP implementation types best fit App 1 and App 2 respectively?"
            ),
            "options": {
                "A": "Unmanaged RAP for App 1 to control new tables manually, and classic SE51 Dynpro screens for App 2 to call legacy function modules.",
                "B": "Managed RAP for both apps, deleting the existing IS-Oil function modules and writing directly into standard SAP tables inside App 2.",
                "C": "Read-only CDS view entities without any Behavior Definition for both apps, since Fiori elements handles database saves automatically.",
                "D": "Managed RAP for App 1 (out-of-the-box CRUD, locking, draft) and Unmanaged RAP (or Managed with Unmanaged Save) for App 2's legacy logic.",
            },
            "correct": "D",
            "explanation": (
                "Managed RAP excels for greenfield apps with new tables because the RAP runtime handles standard CRUD, transactional buffer, locking, and saving automatically. "
                "Unmanaged RAP (or Managed with Unmanaged Save) is designed for brownfield scenarios where existing business logic, BAPIs, or update modules already control persistence."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A developer building a greenfield managed RAP business object for 'Fuel Allocation Requests' (root header `ZI_FuelAlloc` with composition child `ZI_FuelAllocItem`) wants to define which operations are allowed (`create`, `update`, `delete`), mark certain fields mandatory or read-only, configure draft handling, and declare a custom `approveRequest` action. "
                "Which RAP development artifact serves as the contract defining these transactional capabilities?"
            ),
            "options": {
                "A": "The CDS Metadata Extension (`ANNOTATE VIEW`), because all transactional rules and custom action signatures live in `@UI.*` annotations.",
                "B": "The Behavior Definition (BDEF), specifying implementation type, CRUD, locks/ETags, field controls, determinations, validations, and actions.",
                "C": "The OData Service Definition (`DEFINE SERVICE`), which compiles transactional constraints directly into SAP HANA database triggers.",
                "D": "Transaction `SE37`, where developers register one separate RFC function module per Fiori elements Create, Update, and Action button.",
            },
            "correct": "B",
            "explanation": (
                "The Behavior Definition (BDEF) is the central transactional contract of a RAP business object. "
                "It declares implementation type, CRUD operations, locking, ETag, authorization, field controls, determinations, validations, actions, draft behavior, and table mappings, backed by the ABAP Behavior Pool (ABP)."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A business analyst tests a newly built RAP Fiori elements Object Page for creating multi-line Bulk Dispatch Orders. "
                "When a dispatcher is halfway through entering 12 tank compartments and accidentally closes the browser tab (or switches from desktop to tablet), all unsaved data vanishes. "
                "Which RAP capability enables users to pause, resume across sessions/devices, and safely validate incomplete work before persisting active records?"
            ),
            "options": {
                "A": "Disabling optimistic locking (`etag master`) in the BDEF so every user keystroke commits immediately to the active production table.",
                "B": "Persisting half-completed JSON form payloads inside classic ABAP session memory using `EXPORT ... TO MEMORY ID` statements.",
                "C": "Enabling RAP Draft (`with draft`, draft tables, `total etag`, and `Edit`/`Activate`/`Discard`/`Resume`/`draft determine action Prepare`).",
                "D": "Asking Basis administrators to extend the ICM HTTP session timeout profile parameter to 24 hours across all application servers.",
            },
            "correct": "C",
            "explanation": (
                "RAP Draft persists work-in-progress data into dedicated draft tables without polluting active business tables, supporting stateless Fiori UX, multi-device resumption, pessimistic draft locking, and full validation on activation via `draft determine action Prepare`."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP Cloud developer needs to programmatically create and update instances of a custom RAP business object `ZI_FuelAlloc` from inside an Application Job class (and also test transactional behavior inside an ABAP Unit test). "
                "Instead of executing raw SQL `INSERT`/`UPDATE` statements against the underlying database table—which would bypass all RAP validations, determinations, and numbering—what ABAP language construct must be used?"
            ),
            "options": {
                "A": "Entity Manipulation Language (EML), using typed statements like `MODIFY ENTITIES OF`, `READ ENTITIES OF`, and `COMMIT ENTITIES`.",
                "B": "Classic `CALL FUNCTION 'BAPI_TRANSACTION_COMMIT'` immediately following direct Open SQL `INSERT` into the RAP database table.",
                "C": "Outbound HTTP loopback calls via `CL_WEB_HTTP_CLIENT_MANAGER` against the local OData V4 endpoint from inside the same ABAP stack.",
                "D": "Classic `BDC_INSERT` batch-input session queues targeting the SAP Fiori Launchpad semantic object URL programmatically.",
            },
            "correct": "A",
            "explanation": (
                "EML (Entity Manipulation Language) is the native, strongly typed ABAP API for consuming RAP business objects (`READ ENTITIES`, `MODIFY ENTITIES`, `COMMIT ENTITIES`). "
                "Using EML guarantees all BDEF determinations, validations, numbering, locking, and authorizations execute consistently."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "Inside a RAP Behavior Implementation (`lhc_FuelAlloc`), a developer writes a `validation validateQuantity on save` that checks whether `RequestedVolume` is positive and does not exceed tank capacity, and a `determination setDefaultStatus on modify` that initializes `Status = 'NEW'` whenever a new record is created. "
                "Inside `setDefaultStatus`, the developer executes `MODIFY ENTITIES OF ZI_FuelAlloc IN LOCAL MODE ENTITY FuelAlloc UPDATE FIELDS ( Status ) ...`. "
                "Why is the addition `IN LOCAL MODE` critically important inside a BO's own behavior implementation?"
            ),
            "options": {
                "A": "`IN LOCAL MODE` bypasses external read-only field controls, feature controls, and auth checks so internal determinations can update fields.",
                "B": "`IN LOCAL MODE` forces an immediate `COMMIT WORK` to SAP HANA before any downstream RAP validations or save phases execute.",
                "C": "`IN LOCAL MODE` disables Eclipse ADT debugger breakpoints inside local handler classes to accelerate production runtime throughput.",
                "D": "`IN LOCAL MODE` writes modified field values exclusively into the Fiori browser cache without updating the RAP transactional buffer.",
            },
            "correct": "A",
            "explanation": (
                "Fields like `Status`, `CreatedBy`, or calculated totals are normally declared `readonly` in the BDEF so external UI/API callers cannot overwrite them. "
                "Using `IN LOCAL MODE` in internal EML calls lets the BO's own determinations and actions update those protected fields while still routing through the RAP transactional buffer."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "During an unmanaged RAP implementation review, a senior architect discovers that a junior developer placed a `COMMIT WORK AND WAIT` statement inside a custom action handler method (`lhc_...`) right after calling a wrapped classic BAPI. "
                "At runtime, the RAP framework immediately terminates the request with a short dump (`BEHAVIOR_ILLEGAL_STATEMENT`). "
                "Why does RAP strictly prohibit `COMMIT WORK` and `ROLLBACK WORK` inside behavior implementation methods?"
            ),
            "options": {
                "A": "Because ABAP for Cloud Development eliminates database transactions entirely and runs every statement in implicit auto-commit mode.",
                "B": "Because `COMMIT WORK` statements are syntactically permitted only inside CDS View Entity `SELECT` lists and DCL role definitions.",
                "C": "Because OData V4 Gateway automatically executes a `ROLLBACK WORK` immediately after any manual `COMMIT WORK` statement finishes.",
                "D": "Because RAP owns the LUW across interaction and atomic save (`finalize`->`check_before_save`->`save`); explicit commits break atomicity.",
            },
            "correct": "D",
            "explanation": (
                "In RAP, the framework—never the BO handler or saver—owns the database commit boundary (triggered by OData batch end or consumer `COMMIT ENTITIES`). "
                "Executing `COMMIT WORK` inside behavior implementations violates RAP's strict LUW contract and causes an immediate runtime dump (`BEHAVIOR_ILLEGAL_STATEMENT`)."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A RAP developer is building a Fiori elements app using a Base/Interface BO (`ZI_FuelAlloc` + base BDEF) and wants to expose two different services over the same core BO: an internal Operator Fiori elements app (with full create/update/draft/approve capabilities) and a read-only External Auditor Web API (hiding internal cost fields and disabling mutations). "
                "What RAP architectural layer enables exposing multiple tailored views and behavioral subsets without duplicating the core BO implementation?"
            ),
            "options": {
                "A": "Cloning the physical database table, Interface CDS view, base BDEF, and ABP implementation class twice under separate Z-prefixes.",
                "B": "Creating separate Projection CDS Views (`ZC_*`) and Projection BDEFs (`projection;`) per service, exposing only needed fields and actions.",
                "C": "Adding conditional `IF sy-tcode` branching inside the physical DDIC transparent table definition to hide sensitive columns per caller.",
                "D": "Using classic SAP GUI transaction variants in `SHD0` to strip out OData V4 properties and actions at the HTTP reverse proxy layer.",
            },
            "correct": "B",
            "explanation": (
                "RAP's Projection Layer cleanly separates the core reusable Business Object (Interface CDS + Base BDEF/ABP) from service-specific contracts. "
                "Each Projection CDS + Projection BDEF selects only the fields, annotations, and behaviors (`use create`, `use action`, etc.) needed for its specific Fiori UI or Web API."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "In a RAP Fiori elements app with draft enabled, a developer adds a `validation validateDates on save` to reject records where `EndDate < StartDate`. "
                "When a user clicks 'Save' (activating the draft) with an invalid date, the validation fails—yet the user sees no error banner and the record still saves! "
                "Checking the BDEF, the architect notices the developer forgot one essential draft statement. "
                "What must be configured in a draft-enabled BDEF so validations and determinations run during draft activation?"
            ),
            "options": {
                "A": "Change the validation trigger from `on save` to `on read` so the RAP runtime checks date ranges on every OData GET request.",
                "B": "Remove `with draft` from the BDEF because `validation ... on save` methods are incompatible with persistent draft tables in RAP.",
                "C": "Register determinations and validations inside `draft determine action Prepare { validation validateDates; }` in the BDEF.",
                "D": "Reimplement the date comparison as a client-side JavaScript `window.alert` hook inside the Fiori app's `manifest.json` descriptor.",
            },
            "correct": "C",
            "explanation": (
                "In draft-enabled RAP BOs, `draft determine action Prepare` defines which determinations and validations execute before a draft is activated into an active instance (and when Fiori triggers `Prepare` for side effects). "
                "Omitting a validation from `Prepare` prevents it from gating draft activation properly."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An ABAP developer is writing an EML `MODIFY ENTITIES` call to create a new parent `FuelAlloc` header and two child `FuelAllocItem` rows in a single atomic EML statement before final database keys have been assigned. "
                "How does EML correlate the newly created parent instance with its child instances—and report which fields are intentionally filled—within that single `MODIFY ENTITIES` call?"
            ),
            "options": {
                "A": "Commit the parent first with `COMMIT ENTITIES`, query `SELECT MAX(id)` via SQL, and issue a second separate `MODIFY` for children.",
                "B": "Assign a unique `%cid` on the parent create row, link child rows via `%cid_ref` in `CREATE BY \\_Items`, and set `%control` / `FIELDS`.",
                "C": "Pass temporary correlation GUIDs inside custom HTTP `Cookie` headers attached to the local ABAP EML statement call.",
                "D": "Remove primary key flags from both DDIC tables so newly created parent and child rows share blank keys until `save` runs.",
            },
            "correct": "B",
            "explanation": (
                "`%cid` (Content ID) uniquely identifies newly created instances within an EML request before permanent keys exist, while `%cid_ref` links child `CREATE BY` rows to their parent `%cid`. "
                "Using `FIELDS ( ... )` (or populating `%control`) tells the RAP runtime precisely which fields were supplied."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An architect designing a managed RAP BO for 'Excise Tax Certificates' requires strictly gap-free sequential legal certificate numbers (e.g., `CERT-2026-000101`, `000102`) assigned from a number range only when the user actually commits a validated document—never consuming numbers when a draft is discarded or a validation fails. "
                "Which RAP numbering strategy fulfills this strict legal requirement?"
            ),
            "options": {
                "A": "Managed UUID numbering (`numbering : managed`), since 16-byte raw UUIDs automatically format into sequential legal certificate IDs.",
                "B": "Early numbering (`early numbering`) implemented in `earlynumbering_create` the moment the user opens a new draft in Fiori.",
                "C": "Generating the sequential certificate number inside a Fiori elements UI5 controller prior to sending the OData POST request.",
                "D": "Late numbering (`late numbering`), implementing `adjust_numbers` in the saver class (`lsc_*`) during the save sequence after checks pass.",
            },
            "correct": "D",
            "explanation": (
                "Early numbering draws keys during the interaction phase (including drafts that may later be discarded or fail validation), causing gaps. "
                "Late numbering executes inside `adjust_numbers` in the point-of-no-return phase of the RAP save sequence—after all validations pass—ensuring clean, minimal-gap legal numbering."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "On S/4HANA Cloud Private Edition 2023, an oil logistics RAP BO `ZI_BulkDispatch` needs to notify a decoupled side-by-side CAP portal on SAP BTP whenever a dispatch order is approved, without slowing down or risking the ERP save transaction if the BTP network is momentarily unreachable. "
                "Which native RAP capability (available in S/4HANA 2022+) cleanly implements this event-driven notification?"
            ),
            "options": {
                "A": "Declare a RAP Business Event in the BDEF, raise it via `RAISE ENTITY EVENT` in `save_modified`, and deliver via Advanced Event Mesh.",
                "B": "Run a synchronous HTTP POST inside the `approve` action handler and roll back the ERP approval whenever BTP returns HTTP 503.",
                "C": "Schedule a custom background polling job every 5 seconds scanning the entire dispatch table and emailing CSV diffs to SAP BTP.",
                "D": "Invoke an external REST webhook directly from a native SAP HANA SQLScript table trigger outside the ABAP transactional layer.",
            },
            "correct": "A",
            "explanation": (
                "RAP Business Events (natively supported in S/4HANA 2022+) are declared in the BDEF and raised via `RAISE ENTITY EVENT` strictly within the save sequence (`save_modified`). "
                "Events are persisted transactionally with the ERP commit and delivered asynchronously via Event Mesh / Advanced Event Mesh—guaranteeing eventual consistency without coupling ERP availability to BTP."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "In a draft-enabled RAP Fiori elements app, a user edits the `UnitPrice` or `Quantity` field on an Object Page, and expects the read-only `TotalAmount` field (computed by a backend RAP determination) and dynamic button enablement (computed by `get_instance_features`) to refresh immediately on screen without manually clicking 'Save' or pressing F5. "
                "Which RAP BDEF and OData V4 feature triggers this seamless real-time UI refresh?"
            ),
            "options": {
                "A": "Downgrading the Service Binding from OData V4 back to OData V2 and disabling draft mode in the base Behavior Definition.",
                "B": "Inserting a `WAIT UP TO 5 SECONDS` statement inside the RAP determination method so the browser finishes painting before saving.",
                "C": "Declaring RAP Side Effects (`side effects { field ... affects field ..., permissions ( action ... ); }`) with `use side effects` in OData V4.",
                "D": "Injecting a custom jQuery polling loop into the Fiori Launchpad shell plugin to force-reload the browser page every two seconds.",
            },
            "correct": "C",
            "explanation": (
                "RAP Side Effects (defined declaratively in the BDEF and propagated via `use side effects` in the Projection BDEF) tell Fiori elements OData V4 exactly which dependent fields, entities, messages, or action permissions to re-read automatically whenever a triggering field changes or an action executes."
            ),
        },
    ],
    "2.4": [
        {
            "difficulty": "Foundation",
            "question": (
                "An oil and gas enterprise migrating from ECC 6.0 to S/4HANA Cloud Private Edition 2023 has 45 custom IS-Oil configuration tables previously maintained via classic `SM30` table maintenance dialogs and 30 hardcoded operational switches stored in table `TVARVC` (`STVARV`). "
                "During clean core remediation, ATC flags both `SM30` Dynpro views and direct `TVARVC` reads as incompatible with ABAP Cloud (Level A). "
                "What is SAP's strategic Clean Core Level A replacement for custom configuration tables (`SM30`) and `TVARVC` parameter maintenance?"
            ),
            "options": {
                "A": "Granting functional leads direct `SE16N` edit authorizations in production with SAP table change-document logging switched on.",
                "B": "Generating RAP-based Business Configuration Maintenance Objects in ADT with CTS transport integration and Fiori elements apps.",
                "C": "Exporting all 45 custom configuration tables into CSV files stored on a shared network drive read periodically over SFTP.",
                "D": "Building one monolithic classic ABAP Dynpro module pool screen in SE80 to edit all 45 configuration tables without transports.",
            },
            "correct": "B",
            "explanation": (
                "SAP's clean-core Level A successor to `SM30` table maintenance and `TVARVC` parameters is the RAP-based Business Configuration Maintenance Object (available from S/4HANA 2022+ via the ADT generator). "
                "It delivers strongly typed custom tables, draft-enabled Fiori elements UIs, validation logic, authorization checks, and automated CTS transport integration."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP developer follows an SAP Developers tutorial built for SAP BTP ABAP Environment to create a Business Configuration Maintenance Object on an S/4HANA Cloud Private Edition 2023 system. "
                "At the final step, the tutorial instructs the developer to open the generic 'Custom Business Configurations' (CUBCO) Fiori app to immediately view and edit the new configuration table, and to create an IAM App and Business Catalog in ADT for authorization. "
                "Why will those final two tutorial steps NOT work as written on S/4HANA Cloud Private Edition?"
            ),
            "options": {
                "A": "Because RAP Business Configuration Maintenance Objects are unsupported on S/4HANA Cloud Private Edition until release 2028.",
                "B": "Because Private Edition disables all OData V4 UI service bindings and requires maintaining configuration tables via classic `SM30`.",
                "C": "Because CUBCO and IAM apps/catalogs are unavailable on Private Edition; build a dedicated Fiori app with FLP content and a PFCG role.",
                "D": "Because Private Edition automatically grants every dialog user edit rights to all BC objects without any FLP tile or security role.",
            },
            "correct": "C",
            "explanation": (
                "A critical Private Edition nuance is that the generic CUBCO app and ADT IAM apps/Business Catalogs exist only in S/4HANA Cloud Public Edition and SAP BTP ABAP Environment (per KBA 3737693). "
                "On S/4HANA Cloud Private Edition, teams generate the RAP BC object in ADT (2022+) and then build/deploy a dedicated Fiori elements app per object with its own FLP catalog/tile and classic PFCG role."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP developer creates a new custom customizing table `Z_FUEL_TAX_CFG` (Delivery Class `C`) in Eclipse ADT on S/4HANA Cloud Private Edition 2023 and runs the 'Generate ABAP Repository Objects -> Business Configuration Maintenance Object' wizard. "
                "Inspecting the generated CDS views and BDEF, the developer is surprised to see TWO CDS entities instead of one: a root singleton entity (`ZI_FuelTaxCfg_S` with a single constant key `SingletonID = 1`) and a composition child entity (`ZI_FuelTaxCfg`) holding the actual table rows. "
                "Why does SAP's BC Maintenance Object generator use this root singleton + child composition pattern?"
            ),
            "options": {
                "A": "Because RAP Behavior Definitions in ABAP Cloud are technically limited to managing at most one row per physical database table.",
                "B": "Because SAP HANA cannot enforce composite primary keys on transparent tables whose DDIC delivery class is configured as `C`.",
                "C": "Because Fiori elements List Reports cannot render editable table rows unless every child row shares a constant key value of `1`.",
                "D": "Because the singleton anchors the whole table for draft multi-row editing, table-wide locking, total ETag, and CTS transport selection.",
            },
            "correct": "D",
            "explanation": (
                "In a BC Maintenance Object, users typically add, modify, or delete multiple configuration rows in one Fiori session and record all of them into one customizing transport request. "
                "The root singleton entity provides a clean BO anchor for table-level draft locking, total ETag tracking, and transport request selection (`SelectCustomizingTransptReq`)."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A functional consultant migrating from ECC insists on recreating a custom `Z_TVARVC` key-value table with generic columns `NAME`, `TYPE`, `LOW`, and `HIGH` so every team can dump arbitrary parameters into one shared table. "
                "The clean core architect advises replacing `TVARVC` patterns with dedicated, strongly typed Business Configuration Maintenance Objects instead. "
                "What key governance and quality advantages do strongly typed BC Maintenance Objects offer over a generic `TVARVC`-style dump table?"
            ),
            "options": {
                "A": "Typed columns, F4 value helps, RAP validations blocking bad inputs, per-object PFCG security, text tables, and CTS recording.",
                "B": "They allow authorized functional analysts to store and execute raw dynamic ABAP code expressions directly inside the `LOW` column.",
                "C": "They eliminate the need to promote configuration changes through Development, Quality Assurance, and Production CTS transport routes.",
                "D": "They automatically bypass all SAP change-document logging and database audit trails so HANA table storage stays minimal.",
            },
            "correct": "A",
            "explanation": (
                "Generic `TVARVC` tables lack data types, referential integrity, business validations, and granular authorizations—leading to silent production outages from typos. "
                "Dedicated Business Configuration Maintenance Objects enforce domain typing, F4 value helps, RAP validations, per-app PFCG security, and auditable CTS transport governance."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A developer on S/4HANA Cloud Private Edition 2023 generates a Business Configuration Maintenance Object for a Delivery Class `C` (Customizing) table and activates the OData V4 UI Service Binding in ADT. "
                "When the developer previews the app via ADT Preview, edits three rows, and clicks Save, the system requires selecting an open customizing transport request before activation succeeds. "
                "How does the generated RAP BC Behavior Implementation integrate with SAP Change and Transport System (CTS) in ABAP Cloud?"
            ),
            "options": {
                "A": "It launches an operating-system shell command calling `tp addtobuffer` directly from the S/4HANA ABAP dialog work process.",
                "B": "It disables CTS transport recording completely and emails a JSON diff file to the Basis team for manual import into Production.",
                "C": "It invokes unreleased classic function module `TR_OBJECTS_CHECK` inside a Level D core modification to lock table keys.",
                "D": "It uses SAP's released BC/CTS integration (`MBCO`/`TOBJ` and `LHC_RAP_TDAT_CTS`) to validate the request and record keys in `save_modified`.",
            },
            "correct": "D",
            "explanation": (
                "The ADT BC Maintenance Object generator creates a Business Configuration Maintenance Object (`SMBC`) and Transport Object (`TOBJ`) wired into the RAP behavior implementation via SAP's released CTS/BC transport APIs. "
                "This automatically validates client settings, prompts for/verifies the CTS request, and writes changed keys into the transport during save."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A Basis security administrator is configuring production access for a newly deployed dedicated Fiori elements app backed by a Business Configuration Maintenance Object on S/4HANA Cloud Private Edition 2023. "
                "The administrator wants regional pricing analysts to read and edit the 'Excise Tax Rates' BC app, while auditors should have strictly display-only access—without granting broad `S_TABU_DIS` access to other tables. "
                "What authorization setup properly secures this BC Maintenance Object on Private Edition?"
            ),
            "options": {
                "A": "Use PFCG roles (Maintainer vs Display) with FLP catalog, OData V4 service auth, and granular `S_TABU_NAM` or custom RAP auth checks.",
                "B": "Assign the Public Cloud IAM Business Catalog `SAP_CA_BC_IC_LND_BASE_PC` in ADT since Private Edition evaluates cloud IAM catalogs.",
                "C": "Assign both regional pricing analysts and external auditors `SAP_ALL` and instruct auditors not to press the Edit button in Fiori.",
                "D": "Remove `@AccessControl.authorizationCheck` from the CDS view entities and conceal the Edit button purely via browser bookmarks.",
            },
            "correct": "A",
            "explanation": (
                "On S/4HANA Cloud Private Edition, authorization is governed by PFCG roles—not Public Cloud IAM catalogs. "
                "Combining FLP catalog/tile access, OData V4 service authorization, and granular RAP authorization checks (via `get_global_authorizations` / DCL checking `S_TABU_NAM` or a dedicated custom authorization object) cleanly enforces Display vs Maintain privileges."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An energy company has two distinct custom configuration tables to migrate off `SM30`: Table 1 holds structural 'Excise Duty Calculation Rules' that must be strictly changed in Development and transported via CTS through QA to Production; Table 2 holds 'Daily Retail Station Price Overrides' that authorized pricing managers must maintain directly in Production without CTS transport requests. "
                "How should the architect configure the Delivery Class and BC Maintenance Object settings for Table 1 versus Table 2?"
            ),
            "options": {
                "A": "Configure both tables with Delivery Class `S` (System Table) so neither table can ever be modified by customer PFCG roles.",
                "B": "Build Table 1 as a RAP BC Maintenance Object and keep Table 2 on classic `SM30` because BC objects cannot allow production edits.",
                "C": "Use Delivery Class `C` (CTS Dev->QA->Prod) for Table 1 and Delivery Class `A`/Current Settings (validated, PFCG-secured) for Table 2.",
                "D": "Switch Production client `SCC4` globally to 'Changes without automatic recording' so any user can edit every table in Production.",
            },
            "correct": "C",
            "explanation": (
                "Business Configuration Maintenance Objects respect table Delivery Class and transport-recording configuration: Delivery Class `C` enforces Dev-to-Prod CTS governance, while Delivery Class `A` (or Current Settings configuration where appropriate) enables governed, validated direct maintenance in Production without weakening global client protection."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A developer generates a Business Configuration Maintenance Object for a custom table `Z_TERM_SLOTS` and now needs to add language-dependent descriptions (`Terminal Slot Description` in English and Arabic) so the Fiori app displays localized text cleanly. "
                "What clean-core ABAP Cloud modeling pattern supports multi-language descriptions in a BC Maintenance Object?"
            ),
            "options": {
                "A": "Add 25 separate language columns (`DESC_EN`, `DESC_AR`, `DESC_FR`, etc.) directly onto the main customizing transparent table.",
                "B": "Add a companion text table (`Z_TERM_SLOTS_T` with language key) as a child composition and link it via `@ObjectModel.text.association`.",
                "C": "Hardcode English and Arabic labels inside a static UI5 `i18n.properties` file requiring a frontend deployment for every new slot.",
                "D": "Concatenate both English and Arabic text separated by a pipe (`|`) inside one 40-character field and split it in the browser.",
            },
            "correct": "B",
            "explanation": (
                "The ADT Business Configuration Maintenance Object generator natively supports companion text tables (`*_T` with language key) modeled as a child composition and linked via `@ObjectModel.text.association`. "
                "This lets functional users maintain translations directly in the Fiori app and automatically binds localized texts into consuming CDS value helps."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "Once a functional team maintains threshold values inside a newly created Business Configuration Maintenance Object `ZI_FuelMarginCfg`, three other ABAP Cloud RAP applications and an analytical CDS view need to read those configured thresholds at runtime. "
                "What is the clean-core best practice for exposing custom configuration data to other ABAP Cloud packages and apps?"
            ),
            "options": {
                "A": "Instruct every consuming ABAP Cloud app to execute raw `SELECT * FROM z_fuel_margin_cfg` directly against the physical database table.",
                "B": "Replicate the configuration table every midnight into standard table `TVARVC` so consuming ABAP Cloud classes can query `TVARVC`.",
                "C": "Expose a read-only Interface CDS View Entity (`ZI_FuelMarginCfg`, `C1`-released if cross-component) for typed, auth-aware reads.",
                "D": "Grant consuming apps direct read access to the generated draft table (`z_fuel_margin_d`) so they see uncommitted user edits.",
            },
            "correct": "C",
            "explanation": (
                "Consuming custom configuration through a clean Interface CDS View Entity (rather than raw table queries or draft tables) decouples consumers from persistence details, preserves language-dependent text associations, and supports cross-software-component `C1` API contracts."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An S/4HANA Cloud Private Edition 2023 project team has generated 18 Business Configuration Maintenance Objects in ADT and now needs to make all 18 apps accessible on the SAP Fiori Launchpad without the generic CUBCO app. "
                "A junior developer proposes deploying 18 separate monolithic freestyle SAPUI5 apps with hand-written XML views and custom JavaScript table controls. "
                "What far cleaner, lower-TCO Fiori deployment approach should the technical architect mandate on Private Edition?"
            ),
            "options": {
                "A": "Skip Fiori deployment completely and instruct functional analysts to install Eclipse ADT locally to edit tables via ADT Preview.",
                "B": "Generate lightweight annotation-driven Fiori elements apps in BAS over each OData V4 service, deploy, and group in FLP via PFCG.",
                "C": "Merge all 18 unrelated configuration tables into one giant 200-column database table so only one classic `SM30` screen is needed.",
                "D": "Expose all 18 OData V4 UI services anonymously without login credentials and link them directly from a corporate SharePoint wiki.",
            },
            "correct": "B",
            "explanation": (
                "Because CUBCO is unavailable on Private Edition, generating zero-code/annotation-driven Fiori elements apps (using SAP Fiori tools in BAS) over each BC object's OData V4 service takes minutes, requires no custom JS maintenance, and integrates cleanly into a dedicated 'Custom Business Configuration' Fiori Launchpad Space/Page via standard FLP catalogs and PFCG roles."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A developer adds a custom RAP validation `validateOverlap` to a Business Configuration Maintenance Object `ZI_DiscountTier` to ensure no two active discount tiers overlap in effective date range (`ValidFrom`..`ValidTo`) for the same product group. "
                "During testing in the Fiori app, a user enters two overlapping rows in the same draft session and clicks Save, but `validateOverlap` only checks the active database table instead of the current draft instances—missing the conflict between the two newly typed rows! "
                "How should the developer implement cross-row validation properly inside the BC Maintenance Object's RAP Behavior Implementation?"
            ),
            "options": {
                "A": "Disable draft handling on the BC Maintenance Object completely so users can edit at most one table row per browser session.",
                "B": "Run a raw SQL `SELECT` against the active physical table inside `validateOverlap` and ignore the `%is_draft` key component.",
                "C": "Move the date-overlap check into an overnight batch job that emails warnings 12 hours after broken tiers have entered billing.",
                "D": "Use EML `READ ENTITIES` from the root singleton `IN LOCAL MODE BY \\_DiscountTier` (in `Prepare`) to check all active and draft rows.",
            },
            "correct": "D",
            "explanation": (
                "Reading through the root singleton composition via EML `READ ENTITIES ... IN LOCAL MODE` returns the complete, merged transactional view of all configuration rows (including newly created, edited, and deleted rows in the current draft). "
                "Registering that validation in `Prepare` guarantees cross-row consistency before any record is saved or transported."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A programme running S/4HANA Cloud Private Edition 2021 FPS02 wants to adopt the ADT Business Configuration Maintenance Object generator right away for 20 new IS-Oil configuration tables, ahead of their planned upgrade to S/4HANA 2023 next quarter. "
                "Checking SAP's release availability notes for Private Edition, what release constraint must the technical architect flag to project leadership?"
            ),
            "options": {
                "A": "The ADT BC Maintenance Object generator and RAP BC framework became available on Private Edition from S/4HANA 2022, not on 2021.",
                "B": "Business Configuration Maintenance Objects required S/4HANA 1709 and were officially removed starting in S/4HANA 2022 Private Edition.",
                "C": "The ADT BC Maintenance Object generator runs identically across all NetWeaver 7.40+ and S/4HANA 1909+ systems without upgrades.",
                "D": "S/4HANA 2023 removes support for RAP BC Maintenance Objects in favor of migrating all configuration back into classic `SM30` views.",
            },
            "correct": "A",
            "explanation": (
                "As noted in SAP's Private Edition guidance, RAP/Fiori-based Business Configuration Maintenance Objects and the ADT generator became available on-premise / Private Edition starting from S/4HANA 2022. "
                "Aligning the 2022+/2023 upgrade timeline avoids wasted interim workarounds."
            ),
        },
    ],
    "2.5": [
        {
            "difficulty": "Foundation",
            "question": (
                "An ABAP developer is migrating a custom IS-Oil bulk-reconciliation program into an ABAP Cloud class on S/4HANA Cloud Private Edition 2023. "
                "The legacy ECC program recorded operational warnings and errors using classic function modules `BAL_LOG_CREATE`, `BAL_LOG_MSG_ADD`, and `BAL_DB_SAVE` (viewed in `SLG1`), all of which are blocked in ABAP for Cloud Development. "
                "Which released ABAP Cloud API family replaces classic BAL function modules for structured application logging?"
            ),
            "options": {
                "A": "The released `CL_BALI_*` API family (`CL_BALI_LOG`, `CL_BALI_HEADER_SETTER`, `CL_BALI_MESSAGE_SETTER`, `CL_BALI_LOG_DB`) with an `APLO`.",
                "B": "Inserting plain text diagnostic rows directly into SAP standard application log header table `BALHDR` via Open SQL `INSERT`.",
                "C": "Calling `out->write( )` statements inside an `IF_OO_ADT_CLASSRUN` console class during production batch executions.",
                "D": "Invoking classic function module `APPL_LOG_WRITE_DB` through a dynamic `CALL FUNCTION (lv_fm)` expression in ABAP Cloud.",
            },
            "correct": "A",
            "explanation": (
                "In ABAP Cloud, the released `CL_BALI_*` API family replaces classic `BAL_*` function modules. "
                "Developers define an Application Log Object (`APLO`) in ADT, build log headers and items via `CL_BALI_*_SETTER` and `CL_BALI_LOG`, and persist them using `CL_BALI_LOG_DB`."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "A developer needs to convert a nightly ECC batch report previously scheduled via classic `SM36` / `SM37` (and triggered programmatically via `JOB_OPEN`, `JOB_SUBMIT`, and `JOB_CLOSE`) into a clean-core ABAP Cloud background process on S/4HANA Cloud Private Edition 2023. "
                "Which set of ADT development objects and released interfaces implements modern ABAP Cloud Application Jobs?"
            ),
            "options": {
                "A": "A classic executable `REPORT` program, an `SE38` selection variant, and direct SQL inserts into standard batch table `TBTCO`.",
                "B": "A class implementing `IF_APJ_DT_EXEC_OBJECT` & `IF_APJ_RT_EXEC_OBJECT`, registered in `SAJC` & `SAJT`, scheduled via `CL_APJ_RT_API`.",
                "C": "A CDS View Entity annotated with `@Schedule.cron: '0 2 * * *'` executed directly inside the SAP HANA index server process.",
                "D": "A classic remote-enabled function module triggered hourly by an OS-level `cron` script on the RISE application server host.",
            },
            "correct": "B",
            "explanation": (
                "ABAP Cloud replaces classic `SM36`/`JOB_*` batch scheduling with the Application Jobs framework: an execution class implementing `IF_APJ_DT_EXEC_OBJECT` (design-time parameters) and `IF_APJ_RT_EXEC_OBJECT` (runtime execution), linked to a Job Catalog Entry (`SAJC`) and Job Template (`SAJT`), and optionally scheduled via `CL_APJ_RT_API`."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "While implementing unmanaged internal numbering for a custom RAP business object 'Terminal Dispatch Ticket' in ABAP Cloud, a developer tries to invoke classic function module `NUMBER_GET_NEXT` to draw the next ticket number from a custom Number Range Object (`NROB`). "
                "The ABAP for Cloud Development compiler immediately rejects `NUMBER_GET_NEXT` as not released. "
                "Which released ABAP Cloud class and method directly replaces `NUMBER_GET_NEXT`?"
            ),
            "options": {
                "A": "`CL_SYSTEM_UUID=>CREATE_UUID_X16_STATIC` because sequential numeric number ranges are no longer supported in S/4HANA.",
                "B": "Executing `SELECT MAX( ticket_id ) + 1 FROM z_dispatch_ticket` inside the RAP create handler for each new ticket row.",
                "C": "`CL_NUMBERRANGE_RUNTIME=>NUMBER_GET( )` drawing from an ADT Number Range Object (`NROB`) managed via `CL_NUMBERRANGE_INTERVALS`.",
                "D": "Reading, incrementing, and updating a shared counter string stored inside classic parameter table `TVARVC` during save.",
            },
            "correct": "C",
            "explanation": (
                "`CL_NUMBERRANGE_RUNTIME=>NUMBER_GET( )` is the official `C1`-released ABAP Cloud successor to classic `NUMBER_GET_NEXT`. "
                "Using `SELECT MAX(...) + 1` causes race conditions and duplicate-key dumps under concurrent load, whereas `CL_NUMBERRANGE_RUNTIME` guarantees atomic interval allocation."
            ),
        },
        {
            "difficulty": "Foundation",
            "question": (
                "An ECC remediation team discovers that a critical sales pricing adjustment was previously implemented using a classic user exit (`USEREXIT_PRICING_PREPARE_TKOMP` in `MV45AFZZ`), a CMOD customer exit, and two implicit enhancements at the start of standard SAP function modules. "
                "All four patterns fail clean core checks (Level D/C). "
                "What clean-core Level A enhancement technology replaces classic user exits, CMOD/SMOD exits, and implicit enhancements in ABAP Cloud?"
            ),
            "options": {
                "A": "Cloning the standard SAP pricing function module into a `Z_` copy in SE37 and modifying the copied source lines freely.",
                "B": "Registering an SSCR object modification key in SAP for Me so the classic user exit edit is tracked properly in `SE95`.",
                "C": "Creating a native SAP HANA `BEFORE INSERT` database trigger directly on standard SAP sales pricing condition tables.",
                "D": "Implementing SAP-released BAdIs (`C0` Enhancement Spots) via ADT Enhancement Implementations or Key User Custom Logic.",
            },
            "correct": "D",
            "explanation": (
                "Released BAdIs (part of SAP's Enhancement Framework with `C0` release contracts) provide stable, typed, upgrade-safe extension hooks in ABAP Cloud—replacing fragile classic user exits, SMOD/CMOD exits, and Level D implicit enhancements."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An ABAP Cloud Application Job runs every hour to process inbound fuel tank gauge readings, calling a RAP BO via EML and writing detailed diagnostic messages into an application log using `CL_BALI_LOG`. "
                "Operators using the Fiori 'Application Jobs' app complain that when a job finishes with warnings, they have to copy the timestamp, open a completely separate 'Application Logs' app, and hunt manually for the matching log. "
                "How can the developer attach the `CL_BALI_LOG` instance directly to the running Application Job so operators can open the log with one click from the job status row?"
            ),
            "options": {
                "A": "Set `external_id = 'APJ_LINK'` inside `CL_BALI_HEADER_SETTER` without calling `CL_BALI_LOG_DB` to persist the log.",
                "B": "Pass `assign_to_current_appl_job = abap_true` to `CL_BALI_LOG_DB=>get_instance( )->save_log( )` inside `IF_APJ_RT_EXEC_OBJECT~EXECUTE`.",
                "C": "Insert the running background job ID directly into standard SAP job-log table `APJ_W_JOB_LOG` using an Open SQL `INSERT`.",
                "D": "Throw an unhandled `CX_SY_ZERODIVIDE` exception at job completion so transaction ST22 links the runtime dump to the log.",
            },
            "correct": "B",
            "explanation": (
                "`CL_BALI_LOG_DB=>get_instance( )->save_log( )` provides the parameter `assign_to_current_appl_job = abap_true` specifically to bind a `CL_BALI_LOG` record to the executing Application Job. "
                "This surfaces the log icon and severity directly on the job entry in the Fiori Application Jobs app."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "An ABAP Cloud program processes a batch of inventory postings inside an LUW and logs an error using `CL_BALI_LOG`. "
                "When a severe business error occurs, the transactional logic triggers a rollback (`ROLLBACK ENTITIES` / LUW rollback) so partial database updates are undone—but the developer discovers that the application log saved with `save_log( )` ALSO vanished due to the rollback! "
                "Which released `CL_BALI_LOG_DB` method ensures diagnostic error logs survive a transactional rollback?"
            ),
            "options": {
                "A": "Executing an explicit `COMMIT WORK` inside the RAP validation method right before persisting the `CL_BALI_LOG` instance.",
                "B": "Caching diagnostic error messages inside a static `CLASS-DATA` internal table so they survive across primary LUW rollbacks.",
                "C": "Disabling rollback handling completely on failed inventory postings so partial records stay committed alongside the log.",
                "D": "Calling `CL_BALI_LOG_DB=>get_instance( )->save_log_2nd_db_connection( )` to persist logs via an independent secondary DB connection.",
            },
            "correct": "D",
            "explanation": (
                "`save_log_2nd_db_connection( )` writes the `CL_BALI_LOG` entry using an independent secondary database connection with its own commit scope. "
                "As a result, critical failure diagnostics remain durably persisted even when the primary business LUW rolls back."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A developer building an Application Job class (`IF_APJ_DT_EXEC_OBJECT` + `IF_APJ_RT_EXEC_OBJECT`) wants business users scheduling the job in the Fiori 'Application Jobs' app to see structured selection parameters—such as a mandatory `CompanyCode` single parameter, a `Plant` range/select-option table, and a `SimulationMode` checkbox—with default values and input validation before the job is even scheduled. "
                "Which methods of `IF_APJ_DT_EXEC_OBJECT` control the Fiori job parameter UI and defaults?"
            ),
            "options": {
                "A": "`GET_PARAMETERS` defines parameter metadata, kinds (parameter/select-option), and defaults, with optional check interfaces for validation.",
                "B": "Classic ABAP `PARAMETERS` and `SELECT-OPTIONS` statements declared directly inside the execution class's `PUBLIC SECTION`.",
                "C": "A classic Dynpro selection screen `1000` designed in transaction `SE51` and bound directly to the `SAJC` catalog entry.",
                "D": "A manually uploaded JSON parameter manifest attached by each business user before triggering every scheduled job run.",
            },
            "correct": "A",
            "explanation": (
                "Unlike classic reports using `SELECT-OPTIONS`, Application Jobs define their selection UI declaratively in ABAP Cloud via `IF_APJ_DT_EXEC_OBJECT~GET_PARAMETERS` (`et_parameter_def` and `et_parameter_val`), which Fiori Application Jobs renders automatically alongside parameter validation hooks."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A developer implementing unmanaged internal numbering in a RAP BO calls `CL_NUMBERRANGE_RUNTIME=>NUMBER_GET( nr_range_nr = '01' object = 'Z_DISPATCH' quantity = lv_qty ... )` to assign sequential IDs for 15 newly created dispatch headers in a single batch `MODIFY ENTITIES` request. "
                "Rather than calling `NUMBER_GET` 15 separate times inside a `LOOP`, why is passing `quantity = lines( entities )` in one single call a superior pattern—and how does the developer map the returned range back to each entity?"
            ),
            "options": {
                "A": "Passing `quantity > 1` is unsupported in `CL_NUMBERRANGE_RUNTIME` and always raises exception `CX_NR_OBJECT_NOT_FOUND` at runtime.",
                "B": "Passing `quantity` automatically populates the RAP `mapped` response table without requiring any ABAP loop or key assignment.",
                "C": "One call allocates a contiguous block minimizing lock contention; `ev_number` is the upper bound, so start is `ev_number - ev_returned_quantity + 1`.",
                "D": "Passing `quantity` disables interval exhaustion return codes (`ev_returncode`) so sequence numbers silently wrap back to zero.",
            },
            "correct": "C",
            "explanation": (
                "Requesting a block of `quantity` numbers in one `CL_NUMBERRANGE_RUNTIME=>NUMBER_GET` call eliminates repeated database/buffer lock round-trips during mass creates. "
                "The returned `ev_number` is the upper bound of the granted block (with actual count in `ev_returned_quantity`), letting the developer assign every row cleanly in memory while still checking `ev_returncode` for critical-threshold warnings."
            ),
        },
        {
            "difficulty": "Intermediate",
            "question": (
                "A functional consultant and ABAP developer on S/4HANA Cloud Private Edition 2023 are configuring a custom Application Job (`SAJC` / `SAJT`) to be run by operations users in the Fiori 'Application Jobs' app (`F1240`). "
                "Following a BTP ABAP Environment blog, the developer creates an IAM App in ADT, only to find that Private Edition ignores IAM apps and operations users receive an authorization error when searching for the new Job Template. "
                "What Private Edition-specific authorization step (covered in SAP's 'Application Jobs in on-premise systems' guidance) is required?"
            ),
            "options": {
                "A": "Assign all operations users classic `SE38` and `SM36` access because Fiori Application Jobs cannot run `SAJC` templates on Private Edition.",
                "B": "Remove the authorization check flag from the `SAJC` job catalog XML descriptor so any logged-in Fiori user can schedule the job.",
                "C": "Wait 24 hours for SAP BTP Cloud Foundry to synchronize the ADT IAM App automatically into the S/4HANA Private Edition backend.",
                "D": "Grant job catalog permissions via classic PFCG roles (`S_APJ_JCE`, `S_START`, and Fiori Application Jobs app catalog/OData auth), not IAM.",
            },
            "correct": "D",
            "explanation": (
                "Just like BC Maintenance Objects, on-premise / S/4HANA Cloud Private Edition controls Application Job visibility and execution through classic PFCG roles (e.g., `S_APJ_JCE` for job catalog entries plus Fiori Application Jobs app permissions), not BTP/Public Cloud IAM catalogs."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A RAP transactional app on S/4HANA Cloud Private Edition 2023 has a Fiori button action `triggerBulkRecalculation` that takes up to 12 minutes to re-price 50,000 open contracts—far exceeding synchronous HTTP OData gateway timeouts. "
                "The developer wants clicking the RAP action button to immediately schedule an ABAP Cloud Application Job in the background using `CL_APJ_RT_API=>SCHEDULE_JOB( )` and return the scheduled job ID to the user. "
                "Where in the RAP execution lifecycle must `CL_APJ_RT_API=>SCHEDULE_JOB( )` be invoked (or how must it be coordinated) so it does not violate RAP's strict LUW / `COMMIT WORK` rules?"
            ),
            "options": {
                "A": "Coordinate scheduling in the RAP save sequence (`save_modified` with `with additional save` or `bgPF`) so jobs never run on rolled-back LUWs.",
                "B": "Invoke `CL_APJ_RT_API=>SCHEDULE_JOB( )` followed immediately by `COMMIT WORK AND WAIT` inside a RAP `validation on save` method.",
                "C": "Trigger `CL_APJ_RT_API=>SCHEDULE_JOB( )` directly inside a CDS View Entity `CASE` expression during an OData `$count` GET call.",
                "D": "Call classic `JOB_OPEN` and `SUBMIT ... VIA JOB` directly inside the RAP handler's `get_instance_features` method on screen load.",
            },
            "correct": "A",
            "explanation": (
                "In RAP, side effects like scheduling an Application Job (as demonstrated in `SAP-samples/abap-platform-application-jobs`) must respect RAP's transactional LUW contract—triggering during the save phase (`save_modified`) or via bgPF/released async mechanisms so jobs are never orphaned if a validation fails or the LUW rolls back, and never triggering illegal commits in interaction handlers."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "A global energy enterprise is building a reusable core on-stack ABAP Cloud RAP application for 'Terminal Hydrocarbon Accounting' that will be deployed across four regional subsidiaries, each needing slightly different statutory tax-rounding rules without modifying the shared core package. "
                "Following SAP's ABAP Cloud BAdI pattern (`35_BAdIs.md`), how can the core engineering team make their own ABAP Cloud extension cleanly extensible by regional teams?"
            ),
            "options": {
                "A": "Instruct each regional subsidiary team to insert an implicit enhancement directly at the end of the shared core RAP handler class.",
                "B": "Maintain four cloned copies of the entire RAP application—one per country—and merge core defect fixes manually across all four copies.",
                "C": "Define a custom Enhancement Spot and BAdI (with filter like `CountryCode` and `C0` contract), call `GET BADI`/`CALL BADI`, and plug regional impls.",
                "D": "Persist regional ABAP tax formulas as raw text strings in a Z-table and execute them dynamically via `GENERATE SUBROUTINE POOL`.",
            },
            "correct": "C",
            "explanation": (
                "ABAP Cloud fully supports defining and invoking custom BAdIs (`GET BADI` / `CALL BADI` with typed interfaces and filters) inside custom Enhancement Spots. "
                "This cleanly decouples regional statutory variations from the core extension package—keeping both core and regional implementations strictly at Clean Core Level A."
            ),
        },
        {
            "difficulty": "Advanced",
            "question": (
                "An ABAP developer is implementing an SAP `C0`-released BAdI (`BD_SD_SLS_MODIFY_ITEM`) in an S/4HANA Cloud Private Edition ABAP Cloud package to default a custom field on Sales Order items. "
                "Inside the BAdI implementation method, the developer attempts to call `CL_BALI_LOG_DB=>get_instance( )->save_log( )` and `MODIFY ENTITIES OF I_SalesOrderTP` to update another sales order, and ADT/runtime immediately blocks the write operation with a restricted-ABAP / BAdI contract violation. "
                "Why do SAP-released BAdIs enforce strict behavioral restrictions (such as prohibiting direct commits, unexpected EML mutations, or primary-connection DB saves inside synchronous BAdI hooks)?"
            ),
            "options": {
                "A": "Because released BAdIs on S/4HANA Cloud Private Edition are design-time simulation mocks that never execute in live production.",
                "B": "Because released BAdIs execute synchronously inside sensitive SAP BO phases; commits or primary DB/EML side effects corrupt LUW integrity.",
                "C": "Because `CL_BALI_LOG_DB` is classified as an unreleased Level D classic class that cannot be invoked anywhere inside ABAP Cloud.",
                "D": "Because ABAP for Cloud Development forbids declaring local data variables or internal tables inside any BAdI implementation method.",
            },
            "correct": "B",
            "explanation": (
                "Released SAP BAdIs run inside strictly governed transactional phases of SAP standard BOs. "
                "They restrict statements and side effects (no `COMMIT WORK`, no uncontrolled DB writes or EML modifications that violate the active BO phase) so custom logic can safely enrich or validate SAP standard processing without corrupting LUW integrity."
            ),
        },
    ],
}
