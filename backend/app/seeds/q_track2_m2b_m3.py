"""Seed questions for Track 2: Module 2b (2.6–2.11) and Module 3 (3.1–3.10).

Covers ABAP Cloud extensibility, custom code migration, BTP ABAP environment,
Joule for Developers, RAP6xx workshops, and SAP BTP / Business AI Platform
architecture, connectivity, identity, transport, ALM, and security.
"""

QUESTIONS: dict[str, list[dict]] = {
    "2.6": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An energy retailer running SAP S/4HANA Cloud Private Edition needs to capture '
                'a regulatory fuel-grade compliance code on Sales Order items and display it '
                'on the Manage Sales Orders Fiori app, the billing output PDF, and an outbound '
                'OData API consumed by a depot dispatch platform. The functional lead wants to '
                'deliver this without writing classic ABAP code or degrading the system below '
                'Clean Core Level A. Which key-user extensibility approach satisfies all three '
                'propagation requirements in a single governed workflow?'
            ),
            "options": {
                "A": (
                    'Create the field in the Custom Fields Fiori app under the Sales Document '
                    'Item business context, then enable its usage flags for the relevant UIs, '
                    'Adobe Forms templates, and OData APIs before publishing.'
                ),
                "B": (
                    'Add an append structure directly to database table VBAP in SE11, manually '
                    'enhance the classic sales screen exits, and expose the column by '
                    'modifying the standard SAP OData service metadata extension.'
                ),
                "C": (
                    'Define a standalone Custom Business Object in the Custom Business Objects '
                    'app with a manual foreign key to VBELN and POSNR, and require order-entry '
                    'clerks to maintain the compliance code in a separate Fiori tile.'
                ),
                "D": (
                    'Use the Adapt UI mode inside Manage Sales Orders to create a transient '
                    'client-side input field, and configure a SAP Build Process Automation bot '
                    'to copy the entered text into the billing output spool.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'The Custom Fields app generates the persistence extension within the released '
                'business context and automatically propagates the field to enabled Fiori UIs, '
                'CDS views, OData/SOAP APIs, and output forms while staying at Clean Core '
                'Level A. Classic SE11 appends to VBAP with screen exits bypass released '
                'extension points, and Adapt UI alone cannot create new database persistence.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'During a fit-to-standard workshop on SAP S/4HANA Cloud Private Edition, a '
                'finance key user asks to hide three unused fields on the Supplier Invoice '
                'Fiori app, rename a section header to match internal terminology, and group '
                'two existing reference fields together for all accounts payable clerks. No '
                'new database columns or custom calculation rules are required. Which key-user '
                'tool is designed specifically for this layout adjustment?'
            ),
            "options": {
                "A": (
                    'The Custom CDS Views app to clone the underlying analytical query and '
                    'strip out the unwanted fields before publishing a new Fiori tile.'
                ),
                "B": (
                    'The Adapt UI (Key User Adaptation) mode directly within the running SAP '
                    'Fiori application to create a versioned UI variant for the target user '
                    'roles.'
                ),
                "C": (
                    'The Custom Logic app to implement a released UI field-control BAdI that '
                    'dynamically clears and renames the screen labels at runtime.'
                ),
                "D": (
                    'SAP Business Application Studio to generate a full SAPUI5 adaptation '
                    'project and deploy it as a standalone Multi-Target Application to Cloud '
                    'Foundry.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Key User Adaptation (Adapt UI) allows authorized key users to rearrange, '
                'hide, rename, and group existing fields directly inside SAP Fiori apps with '
                'zero coding and clean-core upgrade safety. Building a full BAS adaptation '
                'project or cloning CDS views adds unnecessary developer overhead for simple '
                'layout changes.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A supply-chain functional consultant on S/4HANA Cloud Private Edition needs '
                'to automatically populate a custom delivery-priority indicator on Sales Order '
                "save based on the sold-to party's region and order net value. They want to "
                'stay inside key-user extensibility without triggering a classic ABAP '
                'enhancement request. What technical constraint must the consultant understand '
                'when using the Custom Logic app for this requirement?'
            ),
            "options": {
                "A": (
                    'Custom Logic implementations can call any classic SAP function module or '
                    'perform direct SELECT queries against internal SAP tables as long as they '
                    'pass a syntax check.'
                ),
                "B": (
                    'Custom Logic bypasses all business-object transactional buffers, meaning '
                    'the key user must execute an explicit COMMIT WORK statement at the end of '
                    'the enhancement code.'
                ),
                "C": (
                    'Custom Logic runs inside released SAP BAdIs using a restricted ABAP '
                    'language subset that permits only released CDS views and APIs, blocking '
                    'direct table writes and classic statements.'
                ),
                "D": (
                    'Custom Logic scripts are compiled into JavaScript and executed in the '
                    "user's browser, so they cannot validate or modify orders created via "
                    'background OData API calls.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'The Custom Logic app exposes SAP-released BAdIs that execute server-side in a '
                'restricted ABAP for Key Users syntax, ensuring Clean Core Level A compliance '
                'by allowing only released objects and disallowing direct table writes or '
                'explicit COMMIT WORK statements. Because execution is server-side inside the '
                'BAdI, it applies consistently across UI and API calls.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'An operations team on S/4HANA Cloud Private Edition needs a lightweight table '
                'and Fiori maintenance UI to store safety inspection checklists for '
                'fuel-tanker loading bays, including a header node for the bay and a child '
                'node for checklist items, plus an OData service for a mobile dashboard. No '
                'complex cross-module transactional orchestration is needed. Which key-user '
                'tool fits this requirement most cleanly?'
            ),
            "options": {
                "A": (
                    'Transaction SE11 to create two Z-tables linked by foreign keys, combined '
                    'with an SM30 table maintenance generator exposed through SAP GUI for '
                    'HTML.'
                ),
                "B": (
                    'The Custom Fields app to attach repeating checklist columns onto the '
                    'standard Plant master business context and query them via standard '
                    'reporting.'
                ),
                "C": (
                    'The Manage Workflows app to persist checklist rows inside workflow '
                    'container variables and extract them nightly via a batch spool job.'
                ),
                "D": (
                    'The Custom Business Objects app to model the header-and-item hierarchy, '
                    'generate a standard Fiori maintenance UI, and expose a released OData '
                    'service.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'The Custom Business Objects app is designed for small, structured custom data '
                'models with header-item hierarchies, automatically generating persistence, a '
                'Fiori UI, and an OData service at Clean Core Level A. Classic SE11/SM30 '
                'tables lack modern Fiori/OData capabilities and deviate from clean-core '
                'practices.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A functional consultant migrating from SAP S/4HANA Cloud Public Edition to a '
                'Private Edition implementation is surprised when the Basis team mentions '
                'workbench transport requests for moving Custom Fields and Custom Logic from '
                'DEV to QAS and PRD. How does transport management for key-user extensions '
                'work in SAP S/4HANA Cloud Private Edition?'
            ),
            "options": {
                "A": (
                    'Key-user extensions in Private Edition cannot be transported between '
                    'systems and must be recreated manually in QAS and PRD by an authorized '
                    'administrator.'
                ),
                "B": (
                    'Private Edition uses the Adaptation Transport Organizer (ATO) integrated '
                    'with the classic Change and Transport System (CTS) workbench requests and '
                    'local packages configured by Basis.'
                ),
                "C": (
                    'Key-user extensions are automatically synchronized across DEV, QAS, and '
                    'PRD in real time through SAP Cloud Connector without any transport '
                    'release approval.'
                ),
                "D": (
                    'Private Edition exclusively uses the Export Software Collection and '
                    'Import Collection apps from Public Edition and prohibits CTS transport '
                    'layers.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'In S/4HANA Cloud Private Edition, the Adaptation Transport Organizer (ATO) is '
                'configured (via S_ATO_SETUP) to record key-user extensions into standard CTS '
                'workbench requests using designated prefixes and packages, aligning them with '
                "the customer's existing CTS/ChaRM/Cloud ALM change-control pipeline."
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                "A downstream logistics consultant wants to add a custom field for 'Terminal "
                "Slot Reference' to outbound deliveries in S/4HANA Cloud Private Edition and "
                'also make it available as a filter in an existing custom analytical report '
                'built on a released CDS cube. After creating the field in the Custom Fields '
                'app, the column appears on the delivery UI but is missing from the analytical '
                'query. What is the most likely root cause?'
            ),
            "options": {
                "A": (
                    'Key-user custom fields are stored only in UI personalization tables and '
                    'can never be exposed in analytical CDS views or queries.'
                ),
                "B": (
                    'Analytical CDS cubes in S/4HANA Cloud Private Edition require manual SE11 '
                    'database view regeneration after every key-user field publication.'
                ),
                "C": (
                    'The Data Sources / Reporting usage flags for the relevant CDS views were '
                    'not enabled and republished on the UIs and Reports tab of the Custom '
                    'Fields app.'
                ),
                "D": (
                    'The field name exceeded five characters, which silently disables exposure '
                    'to analytical queries while still permitting transactional Fiori screens.'
                ),
            },
            "correct": 'C',
            "explanation": (
                "In the Custom Fields app, creating a field adds it to the business context's "
                'persistence, but exposure to each UI, report/CDS data source, OData/SOAP API, '
                'or form template must be explicitly enabled on the respective usage tabs and '
                'republished before downstream queries can consume it.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A functional lead proposes using the Custom Logic app to validate incoming '
                'purchase orders against an external third-party fuel-hedging REST API in real '
                'time and update two custom tables when a threshold is breached. The lead '
                'argues this keeps the extension in key-user mode and avoids involving ABAP '
                'developers. Why should the solution architect reject key-user extensibility '
                'for this scenario?'
            ),
            "options": {
                "A": (
                    'The Custom Logic app is strictly limited to read-only UI formatting and '
                    'cannot execute validation checks or raise error messages during Purchase '
                    'Order save.'
                ),
                "B": (
                    'Key-user extensions are classified as Clean Core Level C in Private '
                    'Edition, so any validation rule on Purchase Orders would violate the RISE '
                    'SLA.'
                ),
                "C": (
                    'Purchase Order business contexts are unavailable in Private Edition '
                    'key-user tools because procurement extensions must always be written in '
                    'classic user exits.'
                ),
                "D": (
                    'The Custom Logic app does not support outbound synchronous HTTP calls to '
                    'arbitrary external REST APIs or complex multi-table transactional '
                    'updates, requiring on-stack developer extensibility or a side-by-side BTP '
                    'extension.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Key-user Custom Logic is intentionally scoped for lightweight, synchronous '
                'in-process field derivations and validations using released BAdIs and CDS '
                'views; it cannot invoke arbitrary external REST services or orchestrate '
                'complex multi-table updates. Such requirements belong in developer '
                'extensibility (ABAP Cloud) or a side-by-side SAP BTP extension.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An S/4HANA Cloud Private Edition project is configuring key-user '
                'extensibility for the first time in the DEV system. When a functional '
                'consultant opens the Custom Fields app and clicks Create, the system raises '
                'an error stating that key-user extensibility is not configured for the '
                'client. Which administrative setup step was missed by the Basis team?'
            ),
            "options": {
                "A": (
                    'Running transaction S_ATO_SETUP in the DEV system to define the ATO local '
                    'and sandbox packages, object prefix, and transport mode.'
                ),
                "B": (
                    'Activating the SAP BTP Cloud Connector shadow instance and mapping the '
                    'DEV HTTPS port to a BTP subaccount destination.'
                ),
                "C": (
                    'Switching the global ABAP language version of the entire DEV client from '
                    'Standard ABAP to ABAP for Cloud Development in RZ11.'
                ),
                "D": (
                    'Installing the standalone Custom Business Configurations (CUBCO) Fiori '
                    'app from the SAP Fiori Apps Reference Library.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Before key-user extensibility apps can create and persist objects in S/4HANA '
                'Cloud Private Edition, Basis must execute transaction S_ATO_SETUP to '
                'configure the Adaptation Transport Organizer (ATO) packages, '
                'namespace/prefix, and CTS transport integration.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A business analyst wants to build a key-user Custom Business Object to store '
                'daily refinery blend prices and enforce a custom validation that prevents '
                'overlapping validity dates before saving. After generating the Custom '
                'Business Object, how can the analyst add this validation without leaving '
                'key-user extensibility?'
            ),
            "options": {
                "A": (
                    'Open the generated database table in SE80 and insert an ABAP form routine '
                    'into the classic table maintenance event 01.'
                ),
                "B": (
                    'Export the Custom Business Object definition to JSON, edit the validation '
                    'rules in VS Code, and re-import it through SAP Cloud Transport '
                    'Management.'
                ),
                "C": (
                    'Attach a classic SAP Business Workflow approval task that deletes invalid '
                    'rows asynchronously after they have already been committed to the '
                    'database.'
                ),
                "D": (
                    'Enable the Logic Determination/Validation option on the Custom Business '
                    'Object node and implement the Before Save logic in the built-in Custom '
                    'Logic editor.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Custom Business Objects support built-in node-level logic hooks (such as '
                'After Modification and Before Save) that are implemented directly in the '
                'key-user Custom Logic editor using the restricted ABAP language version, '
                'preserving Clean Core Level A compliance.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise architecture board is reviewing a proposal to build 18 Custom '
                'Business Objects in S/4HANA Cloud Private Edition to run a full hydrocarbon '
                'secondary-distribution scheduling application with complex locking, '
                'multi-step draft handling, background job scheduling, and custom Fiori '
                'floorplans. What is the primary architectural risk of implementing this scope '
                'with key-user Custom Business Objects instead of ABAP Cloud developer '
                'extensibility (RAP)?'
            ),
            "options": {
                "A": (
                    'Custom Business Objects are automatically deleted during every SAP '
                    'S/4HANA Feature Package Stack upgrade and require full manual '
                    're-creation.'
                ),
                "B": (
                    'Custom Business Objects are classified as Clean Core Level D '
                    'modifications and block ATC transport release gates in Private Edition.'
                ),
                "C": (
                    'Custom Business Objects lack full RAP capabilities such as custom draft '
                    'workflows, fine-grained authorization objects, ABAP Unit test suites, and '
                    'complex transactional orchestration, causing maintainability bottlenecks.'
                ),
                "D": (
                    'Custom Business Objects cannot store more than 1,000 rows per client and '
                    'cannot be queried by released Custom CDS Views.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Key-user Custom Business Objects are ideal for simple data models, but '
                'complex enterprise applications requiring draft handling, rich Fiori elements '
                'annotations, custom PFCG authorization objects, automated ABAP Unit tests, '
                'and background processing should be built with on-stack ABAP Cloud (RAP) '
                'developer extensibility or side-by-side on SAP BTP.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'During an S/4HANA Cloud Private Edition project, a developer wants to read a '
                'key-user custom field (YY1_TERMINAL_ID_SDI) inside an on-stack ABAP Cloud RAP '
                'application built in ADT. The developer notices that the field was created '
                'via the Custom Fields app in the Sales Document Item business context. What '
                'must be ensured so the ABAP Cloud class can access this field cleanly without '
                'ATC violations?'
            ),
            "options": {
                "A": (
                    'The developer must switch their RAP package language version back to '
                    'Standard ABAP so they can run SELECT * directly against database table '
                    'VBAP.'
                ),
                "B": (
                    'The custom field must be enabled for the relevant released CDS view (such '
                    'as I_SalesOrderItem) in the Custom Fields app, allowing the ABAP Cloud '
                    'code to consume it via that released C1 view.'
                ),
                "C": (
                    'The Basis administrator must manually add table VBAP to the '
                    'Cloudification Repository allow-list so ATC ignores direct table access.'
                ),
                "D": (
                    'The key user must export the field as an RFC function module so the ABAP '
                    'Cloud package can invoke it over a loopback Cloud Connector destination.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Key-user custom fields propagate into released SAP CDS views (like '
                'I_SalesOrderItem) when enabled for those data sources in the Custom Fields '
                'app. On-stack ABAP Cloud code can then consume the extended released CDS view '
                'natively while remaining fully compliant with Clean Core Level A.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A governance lead notices that multiple functional consultants in DEV are '
                'creating overlapping Custom Fields on the Business Partner context (such as '
                'YY1_CREDIT_TIER and YY1_CUST_TIER) and publishing Custom Logic BAdIs without '
                'peer review or naming standards. Which governance practice best prevents '
                'key-user extensibility sprawl in S/4HANA Cloud Private Edition?'
            ),
            "options": {
                "A": (
                    'Establish a fit-to-standard design gate, restrict ATO publishing roles in '
                    'DEV to designated key-user stewards, enforce naming conventions, and '
                    'route ATO workbench transports through normal QA testing and Change '
                    'Advisory approval.'
                ),
                "B": (
                    'Revoke all key-user extensibility roles permanently and mandate that '
                    'every field addition be coded as a classic SE11 append structure by ABAP '
                    'developers.'
                ),
                "C": (
                    'Allow key users to create extensions directly in the Production system so '
                    'only urgent fields are added, avoiding DEV clutter.'
                ),
                "D": (
                    'Disable transport recording in S_ATO_SETUP so all key-user fields remain '
                    'in $TMP until the next major S/4HANA release upgrade.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Even though key-user tools produce Clean Core Level A artifacts, ungoverned '
                'creation causes data-model duplication and maintenance debt. Restricting '
                'authorizations in DEV, reviewing designs against fit-to-standard criteria, '
                'and promoting changes via controlled CTS workbench transports ensures clean '
                'governance.'
            ),
        },
    ],
    "2.7": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An oil and gas enterprise running RISE with SAP S/4HANA Cloud Private Edition '
                "plans to build new on-stack extensions using ABAP Cloud ('embedded "
                "Steampunk') alongside its existing IS-Oil modules. Before approving the "
                'architecture, the program manager asks what minimum S/4HANA release and '
                'development toolset are required for on-stack ABAP Cloud developer '
                'extensibility. What is the accurate answer?'
            ),
            "options": {
                "A": (
                    'On-stack ABAP Cloud is available from SAP S/4HANA 1809 onward and can be '
                    'developed interchangeably in SE80, SE38, or ADT in Eclipse.'
                ),
                "B": (
                    'On-stack ABAP Cloud is available from SAP S/4HANA 2022 onward and '
                    'requires ABAP Development Tools (ADT) in Eclipse, not classic SAP GUI '
                    'SE80.'
                ),
                "C": (
                    'On-stack ABAP Cloud is exclusive to SAP S/4HANA Cloud Public Edition; '
                    'Private Edition customers can only use ABAP Cloud on a separate BTP '
                    'tenant.'
                ),
                "D": (
                    'On-stack ABAP Cloud requires migrating all legacy Z-code out of the '
                    'system first and enabling a mandatory global lock that disables Standard '
                    'ABAP.'
                ),
            },
            "correct": 'B',
            "explanation": (
                "Developer extensibility with on-stack ABAP Cloud ('embedded Steampunk') was "
                'introduced in SAP S/4HANA and SAP S/4HANA Cloud Private Edition starting with '
                'release 2022. Development is performed in ABAP Development Tools (ADT) in '
                'Eclipse, while legacy Standard ABAP packages can coexist during gradual '
                'modernization.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'An ABAP team on SAP S/4HANA Cloud Private Edition 2023 is setting up a new '
                'package hierarchy for greenfield Clean Core Level A developments. They want '
                'the compiler itself to enforce ABAP Cloud syntax and block accidental calls '
                'to unreleased SAP tables, function modules, or classic Dynpro statements. How '
                'is this enforcement configured on-stack?'
            ),
            "options": {
                "A": (
                    "Add a comment pragma '##CLEAN_CORE' at the top of each Z-report in SE38 "
                    'so the extended program check rejects classic statements.'
                ),
                "B": (
                    'Delete SAP GUI authorizations (S_TCODE) from all developer PFCG roles '
                    "while leaving the package language version set to 'Standard ABAP'."
                ),
                "C": (
                    "Set the package's ABAP Language Version property to 'ABAP for Cloud "
                    "Development' inside a dedicated software component or package hierarchy "
                    'in ADT.'
                ),
                "D": (
                    'Move all new packages into the $TMP local package, which automatically '
                    'enforces ABAP Cloud compiler rules in Private Edition.'
                ),
            },
            "correct": 'C',
            "explanation": (
                "Setting the ABAP Language Version to 'ABAP for Cloud Development' on a "
                'package or software component instructs the ABAP compiler and syntax check to '
                'permit only cloud-enabled language statements and SAP-released APIs '
                '(C1-released objects), guaranteeing Level A compliance at design time.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A Private Edition customer has a critical IS-Oil requirement that requires '
                'tightly coupled, low-latency reads across millions of logistics rows and '
                'synchronous transactional consistency within the same database LUW as '
                'standard S/4HANA posting. The architect is deciding between on-stack ABAP '
                'Cloud (embedded Steampunk) and a side-by-side CAP application on SAP BTP. Why '
                'is on-stack ABAP Cloud the stronger architectural fit here?'
            ),
            "options": {
                "A": (
                    'On-stack ABAP Cloud allows developers to modify standard SAP programs '
                    'directly in the same LUW, whereas SAP BTP CAP prohibits all SAP '
                    'integration.'
                ),
                "B": (
                    'Side-by-side CAP applications on SAP BTP cannot connect to S/4HANA Cloud '
                    'Private Edition because Cloud Connector only supports ABAP runtimes.'
                ),
                "C": (
                    'On-stack ABAP Cloud automatically converts every classic IS-Oil BAPI into '
                    'a released public REST service without any wrapper design.'
                ),
                "D": (
                    'On-stack ABAP Cloud avoids network latency and data replication by '
                    'running directly in the S/4HANA stack with native access to released CDS '
                    'views and the same transactional LUW.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Tightly coupled extensions that depend on high-volume local data joins, low '
                'latency, and shared transactional consistency with S/4HANA belong on-stack in '
                'ABAP Cloud. Side-by-side extensions on BTP shine when decoupling lifecycles, '
                'integrating multiple systems, or serving external user populations.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'While building a new ABAP Cloud RAP service on S/4HANA Cloud Private Edition '
                '2023 to manage retail fuel-station replenishment, a developer discovers that '
                'the required IS-Oil posting BAPI is a classic SAP API (Clean Core Level B) '
                'and has no C1-released ABAP Cloud successor yet. Following the SAP RAP640 '
                'pattern for mitigating missing released APIs, how should the developer '
                'structure the solution?'
            ),
            "options": {
                "A": (
                    'Create a thin, dedicated wrapper class in a separate Standard ABAP '
                    'package that calls the classic BAPI, release that wrapper with the C1 '
                    'contract for internal ABAP Cloud use, and keep the main RAP application '
                    'in ABAP Cloud.'
                ),
                "B": (
                    'Switch the entire RAP application package back to Standard ABAP so every '
                    'CDS view, behavior implementation, and UI service can call classic APIs '
                    'freely.'
                ),
                "C": (
                    'Copy the SAP standard function group into the Z-namespace, change its '
                    'language version to ABAP for Cloud Development, and maintain the cloned '
                    'logic.'
                ),
                "D": (
                    'Expose the classic BAPI over unauthenticated HTTP via SICF and call it '
                    'back into the same S/4HANA system through a loopback BTP destination.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'The RAP640 mitigation pattern isolates classic/Level B API usage inside a '
                'small, strictly governed Standard ABAP wrapper class released via the C1 '
                "contract ('Use System-Internally'). The main RAP application remains in ABAP "
                'for Cloud Development, so when SAP later releases an official Level A API, '
                'only the wrapper internals need to be swapped.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An ABAP architect is configuring software components and packages in S/4HANA '
                'Cloud Private Edition 2023 to cleanly separate Clean Core Level A ABAP Cloud '
                'developments from legacy Standard ABAP code and Level B API wrappers. Why '
                'does SAP recommend placing ABAP Cloud objects and Standard ABAP wrappers in '
                'separate packages or software components?'
            ),
            "options": {
                "A": (
                    'SAP S/4HANA transport requests refuse to contain objects from more than '
                    'one ABAP language version inside the same CTS release.'
                ),
                "B": (
                    'Standard ABAP packages are stored in a separate HANA tenant database that '
                    'cannot share memory with ABAP Cloud packages at runtime.'
                ),
                "C": (
                    'Clear package boundaries enforce language-version rules automatically, '
                    'keep wrapper dependencies explicit via C1 release contracts, and simplify '
                    'ATC clean-core governance reporting.'
                ),
                "D": (
                    'ADT in Eclipse can only open one language version per SAP system unless '
                    'legacy code is moved to a separate software component.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Separating ABAP Cloud packages from Standard ABAP wrapper packages allows the '
                'package-level ABAP language version to act as a strict guardrail, keeps '
                'classic API dependencies isolated behind explicit C1 contracts, and makes ATC '
                'clean-core tracking and future remediation straightforward.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A developer in S/4HANA Cloud Private Edition wants to extend an SAP-delivered '
                'RAP Business Object (such as Sales Order or Purchase Order) with a custom '
                'validation and an additional determination using developer extensibility. '
                'What must be true about the standard SAP RAP Business Object before the '
                'developer can create a behavior extension in ABAP Cloud?'
            ),
            "options": {
                "A": (
                    'The developer must first obtain an SAP SSCR object modification key from '
                    'SAP for Me to unlock the standard Behavior Definition.'
                ),
                "B": (
                    'The SAP RAP Business Object must be unmanaged, because managed RAP BOs '
                    'cannot support field or behavior extensions in Private Edition.'
                ),
                "C": (
                    'The developer must clone the standard BDEF into the Z-namespace and '
                    'redirect the standard Fiori launchpad tile to the cloned OData service.'
                ),
                "D": (
                    'The SAP RAP Business Object and its underlying CDS entities must be '
                    'marked as extensible and released with the C0 (Extend) contract by SAP.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Clean-core RAP BO extensibility requires the standard SAP Business Object to '
                'be explicitly enabled for extensibility and released under the C0 (Extend) '
                'contract. This enables upgrade-stable field, node, and behavior extensions '
                'without modifying standard SAP artifacts.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'Following the RAP640 pattern on S/4HANA Cloud Private Edition 2023, a team '
                'builds a Standard ABAP wrapper class `ZCL_WRAP_ISOIL_TICKET` that calls a '
                'classic IS-Oil BAPI, and wants to invoke it from an ABAP Cloud RAP '
                'unmanaged-save behavior implementation. When the developer tries to reference '
                "the wrapper in the ABAP Cloud class, the compiler reports 'Object "
                "ZCL_WRAP_ISOIL_TICKET is not released for ABAP for Cloud Development'. What "
                'exact action in ADT resolves this cleanly?'
            ),
            "options": {
                "A": (
                    "Change the RAP behavior implementation class's language version to "
                    'Standard ABAP while leaving the BDEF in ABAP for Cloud Development.'
                ),
                "B": (
                    'Maintain the API State on `ZCL_WRAP_ISOIL_TICKET` (and any custom DDIC '
                    "interface types it exposes) to 'Released' for contract C1 (Use "
                    "System-Internally) with visibility 'Use in Cloud Development'."
                ),
                "C": (
                    'Add `ZCL_WRAP_ISOIL_TICKET` to an ATC exemption list so the ABAP compiler '
                    'skips syntax validation during activation.'
                ),
                "D": (
                    'Convert the wrapper class into a classic RFC-enabled function module so '
                    "ABAP Cloud can call it with `CALL FUNCTION ... DESTINATION 'NONE'`."
                ),
            },
            "correct": 'B',
            "explanation": (
                'In ADT, releasing the custom wrapper class (and its public interface types) '
                "with API State C1 ('Use System-Internally' -> 'Use in Cloud Development') "
                'exposes a controlled, typed facade to ABAP Cloud packages. ATC exemptions do '
                'not bypass the ABAP Cloud compiler check.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'When implementing a Level B wrapper class under the RAP640 pattern in S/4HANA '
                'Cloud Private Edition, a junior developer proposes returning raw SAP classic '
                "table types (such as `BAPIRET2_T` and `VBAK`) directly in the wrapper's "
                'public method signature, then releasing the wrapper with C1. What problem '
                'will occur when the ABAP Cloud RAP consumer compiles against this wrapper?'
            ),
            "options": {
                "A": (
                    'The syntax check will fail because every parameter type exposed in the '
                    'public signature of a C1-released wrapper must itself be C1-released or a '
                    'built-in/custom released type visible to ABAP Cloud.'
                ),
                "B": (
                    'The code will compile cleanly, but HANA will convert all classic DDIC '
                    'structures into JSON strings at runtime, degrading throughput.'
                ),
                "C": (
                    'Using classic SAP structures in a C1 wrapper automatically promotes those '
                    'underlying SAP tables to Clean Core Level A in the Cloudification '
                    'Repository.'
                ),
                "D": (
                    'The wrapper will work in DEV and QAS, but CTS transport import into PRD '
                    'will strip out any method parameters referencing classic DDIC types.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'A C1-released wrapper must present a cloud-compatible public interface: its '
                'method signatures cannot expose unreleased SAP DDIC structures or tables. The '
                'wrapper must map internal classic structures (like `BAPIRET2_T` or `VBAK`) to '
                'ABAP Cloud-compatible types or custom C1-released interface types inside its '
                'private implementation.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An S/4HANA Cloud Private Edition team is implementing an on-stack ABAP Cloud '
                'RAP application that uses a Level B wrapper around a classic BAPI inside the '
                '`save_modified` method of an unmanaged-save RAP BO. The classic BAPI '
                'internally calls `COMMIT WORK` if a flag is not suppressed, and logs errors '
                'to the classic BAL buffer. What critical RAP transactional rule must the '
                'wrapper enforce?'
            ),
            "options": {
                "A": (
                    'The wrapper must invoke `BAPI_TRANSACTION_COMMIT` immediately after the '
                    'BAPI call so the RAP framework detects the committed database state.'
                ),
                "B": (
                    'The wrapper must call `CALL FUNCTION ... IN NEW TASK` without waiting so '
                    'the BAPI runs outside SAP database locking rules.'
                ),
                "C": (
                    'The wrapper must execute `WAIT UP TO 5 SECONDS` after the BAPI call to '
                    'prevent dirty reads by the Fiori elements UI.'
                ),
                "D": (
                    'The wrapper must never trigger `COMMIT WORK` or `ROLLBACK WORK` inside '
                    'the RAP save sequence; it must let the RAP LUW orchestrate the commit and '
                    'map BAPI return messages into RAP `reported` and `failed` structures.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'In RAP, transactional control belongs strictly to the RAP LUW; calling '
                '`COMMIT WORK` or `ROLLBACK WORK` inside the RAP save sequence causes a '
                'runtime dump (`BEHAVIOR_ILLEGAL_STATEMENT`). Wrappers must suppress internal '
                'commits and return errors cleanly via RAP `failed`/`reported` structures.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A team on S/4HANA Cloud Private Edition 2023 wants to keep its custom '
                'wrappers compliant with the clean core level model (Levels A–D) defined in '
                'SAP Note 3578329. Developer A wraps a classic SAP-documented BAPI classified '
                'as Level B in the Cloudification Repository, while Developer B wraps an '
                'internal unreleased SAP table write (`UPDATE VBAK`) classified as Level D and '
                "releases the wrapper with C1. How does SAP's clean core governance evaluate "
                "Developer B's wrapper?"
            ),
            "options": {
                "A": (
                    'Releasing the custom wrapper class with the C1 API state automatically '
                    'upgrades the encapsulated `UPDATE VBAK` statement to Clean Core Level A '
                    'compliance.'
                ),
                "B": (
                    'Wrapping a Level D direct SAP table write does not make it compliant; ATC '
                    'Clean Core checks on the wrapper package still flag the Level D '
                    'violation, unlike Level B.'
                ),
                "C": (
                    'Both wrappers are flagged as Clean Core Level D because Private Edition '
                    'prohibits Standard ABAP wrapper packages from invoking any classic SAP '
                    'BAPIs.'
                ),
                "D": (
                    "Developer B's wrapper is preferred for Private Edition because direct "
                    '`UPDATE` statements avoid BAPI overhead and bypass upgrade impact during '
                    'FPS updates.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'The RAP640 wrapper pattern is meant for controlled mitigation using released '
                'or classic APIs (Level B) when no Level A API exists—never as a loophole to '
                'hide Level D violations like direct writes to SAP standard tables. Running '
                'ATC Clean Core checks across wrapper packages ensures governance visibility.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An S/4HANA Cloud Private Edition customer wants to build a developer BAdI '
                'implementation using ABAP Cloud to inject custom pricing-relevant '
                'calculations into an SAP-released enhancement spot. Unlike the key-user '
                'Custom Logic app, what additional capability does on-stack developer '
                'extensibility provide for released BAdIs in ADT?'
            ),
            "options": {
                "A": (
                    'Developers can use implicit enhancements at the start and end of any SAP '
                    'standard form routine without needing a released BAdI definition.'
                ),
                "B": (
                    'Developer BAdI implementations automatically bypass all SAP authorization '
                    'checks and run with SAP_ALL privileges in Production.'
                ),
                "C": (
                    'Developers can use full ABAP Cloud object-oriented modularization, custom '
                    'classes, custom CDS views, ABAP Unit tests, debugger breakpoints, and '
                    'access to C1-released internal wrappers within the BAdI implementation.'
                ),
                "D": (
                    'Developer BAdI implementations are stored on SAP BTP Cloud Foundry and '
                    'invoked synchronously over HTTPS for every pricing condition record.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Implementing released BAdIs via ADT developer extensibility unlocks full ABAP '
                'Cloud engineering capabilities—helper classes, CDS views, ABAP Unit tests, '
                'full debugging, and controlled C1 wrapper consumption—while keeping the '
                'extension upgrade-safe.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A technical lead is evaluating how to transport an on-stack ABAP Cloud RAP '
                'application (including CDS views, BDEF, service binding, and an OData V4 UI '
                'service) from DEV to QAS and PRD in S/4HANA Cloud Private Edition 2023. How '
                'does activation and authorization deployment differ from SAP BTP ABAP '
                'environment (Steampunk) or Public Edition?'
            ),
            "options": {
                "A": (
                    'Private Edition uses classic CTS workbench transports, `/IWFND/V4_ADMIN` '
                    '(or ADT service binding publication), and PFCG roles/Fiori Launchpad '
                    'catalogs rather than BTP IAM apps and communication arrangements.'
                ),
                "B": (
                    'Private Edition requires exporting the RAP app via abapGit to GitHub and '
                    'importing it into PRD via SAP Cloud Transport Management.'
                ),
                "C": (
                    'Private Edition automatically generates public-cloud IAM business '
                    'catalogs and prohibits PFCG role assignment for RAP OData V4 services.'
                ),
                "D": (
                    'Private Edition cannot publish OData V4 RAP services on-stack; all RAP '
                    'services must be published as OData V2 through transaction SEGW.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'In S/4HANA Cloud Private Edition, on-stack ABAP Cloud RAP applications are '
                'transported via standard CTS workbench requests, published as OData V4 '
                'services via ADT/Gateway administration, and secured through PFCG roles and '
                'Fiori Launchpad catalogs/spaces—unlike BTP ABAP environment and Public '
                'Edition, which use IAM apps and business catalogs.'
            ),
        },
    ],
    "2.8": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An energy company is preparing a brownfield system conversion from SAP ECC '
                '6.0 (with extensive IS-Oil custom code) to SAP S/4HANA Cloud Private Edition '
                '2023. Before running remediation sprints, the migration lead wants to '
                'identify which of the 9,500 custom Z-objects are actually executed in '
                'Production over a full annual business cycle so dead code can be retired '
                'instead of remediated. Which tool combination should be activated in ECC '
                'Production?'
            ),
            "options": {
                "A": (
                    'SQL Trace (ST05) left continuously active for all dialog users across all '
                    'application servers for twelve months.'
                ),
                "B": (
                    'Code Inspector (SCI) executed on the DEV system to count the number of '
                    'lines of code per Z-program.'
                ),
                "C": (
                    'ABAP Call Monitor (SCMON) paired with Aggregate Usage Data (SUSG) so raw '
                    'execution traces are aggregated persistently across log rotations and '
                    'month-end/year-end cycles.'
                ),
                "D": (
                    'Transaction SPAU executed on ECC Production prior to the conversion to '
                    'automatically archive unreferenced Z-reports.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'SCMON captures fine-grained runtime usage with minimal performance overhead, '
                'and SUSG aggregates SCMON data persistently so usage statistics survive log '
                'rotations and cover seasonal/year-end runs. This usage snapshot feeds the '
                'Custom Code Migration app to scope out unused custom code.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'During an ECC-to-S/4HANA conversion, a Basis consultant explains the roles of '
                'transactions SPDD and SPAU to a newly onboarded ABAP developer. Which '
                'statement accurately distinguishes SPDD from SPAU in the conversion process?'
            ),
            "options": {
                "A": (
                    'SPDD is used exclusively for custom Z-reports in the customer namespace, '
                    'whereas SPAU is used only for SAP BTP Cloud Foundry destinations.'
                ),
                "B": (
                    'SPDD runs after go-live to optimize HANA SQL statements, whereas SPAU '
                    'runs in ECC before SUM starts to delete unused custom tables.'
                ),
                "C": (
                    'SPDD and SPAU have been completely replaced by the Custom Fields Fiori '
                    'app in S/4HANA Cloud Private Edition and are no longer executed during '
                    'brownfield conversions.'
                ),
                "D": (
                    'SPDD adjusts ABAP Dictionary (DDIC) modifications such as tables, data '
                    'elements, and domains during the upgrade/conversion before activation, '
                    'whereas SPAU adjusts repository objects (programs, classes, function '
                    'modules, notes) after the upgrade completes.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'During a system conversion (SUM), SPDD handles modifications to ABAP '
                'Dictionary objects (domains, data elements, tables) before database '
                'conversion, while SPAU handles repository modifications (programs, function '
                'modules, classes, SAP Notes) afterward—ideally resetting modifications back '
                'to standard wherever possible for a cleaner core.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'An ABAP migration lead wants to analyze ECC 6.0 custom code for S/4HANA 2023 '
                'readiness—such as MATNR 40-character expansion, deprecated tables like '
                'VBUK/VBUP and KONV, and missing ORDER BY clauses—before the ECC sandbox is '
                "converted. What is SAP's recommended architecture for running these S/4HANA "
                'readiness checks?'
            ),
            "options": {
                "A": (
                    'Import the S/4HANA Simplification Database into a central remote ATC '
                    'check system (such as an S/4HANA system or SAP BTP ABAP environment) and '
                    'execute remote ATC checks over RFC against the ECC source system.'
                ),
                "B": (
                    'Install the S/4HANA 2023 kernel directly onto the ECC 6.0 Production '
                    'system and run Extended Program Check (SLIN) locally.'
                ),
                "C": (
                    'Export all ECC custom code to spreadsheets and manually cross-check every '
                    'SELECT statement against the SAP Help Portal PDF.'
                ),
                "D": (
                    'Wait until after the Production system is converted to S/4HANA 2023 and '
                    'fix runtime dumps reactively during hypercare.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'SAP recommends setting up a central ATC check system (on a recent ABAP '
                'release or SAP BTP ABAP environment) loaded with the target Simplification '
                'Database and running remote ATC checks via RFC against ECC. This uncovers '
                'mandatory S/4HANA adaptations early without upgrading ECC first.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An enterprise team is using the SAP Fiori Custom Code Migration (CCM) app on '
                'a central ATC system (or SAP BTP ABAP environment) to plan its ECC-to-S/4HANA '
                'Private Edition 2023 conversion. After loading SUSG usage data from ECC '
                'Production and running the `S4HANA_READINESS_2023` check variant, what key '
                'value does the CCM app deliver beyond a raw ATC findings list?'
            ),
            "options": {
                "A": (
                    'It automatically rewrites all classic Dynpro transactions into Fiori '
                    'elements RAP applications without developer review.'
                ),
                "B": (
                    'It correlates ATC findings with SUSG usage data to scope in-use vs unused '
                    'code, identifies findings solvable via automated ADT quick fixes, and can '
                    'generate a deletion transport for unused code during SUM.'
                ),
                "C": (
                    'It replaces the Software Update Manager (SUM) and executes the full HANA '
                    'database migration directly from the browser.'
                ),
                "D": (
                    'It automatically purchases SAP BTP entitlements for every custom Z-report '
                    'that fails the S/4HANA readiness check.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'The Custom Code Migration app combines Simplification DB ATC findings with '
                'SUSG production usage data to scope remediation effort, highlight findings '
                'that support automated ADT quick fixes, track clean-core readiness, and '
                'optionally generate a deletion list to remove dead code during conversion.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'After running remote ATC checks for S/4HANA 2023 readiness on 4,000 in-use '
                'custom programs, the team sees 1,800 findings related to direct reads on '
                'deprecated tables `KONV` (replaced by `PRCD_ELEMENTS`), `VBUK`/`VBUP`, and '
                'missing `ORDER BY` clauses after `SELECT` for HANA. How should the team '
                'accelerate remediation without introducing manual copy-paste errors?'
            ),
            "options": {
                "A": (
                    'Create custom database views named `KONV` and `VBUK` in the Z-namespace '
                    'so legacy SQL queries continue working unmodified.'
                ),
                "B": (
                    'Suppress all 1,800 ATC findings with pseudo-comments so the migration '
                    'dashboard turns green before QA testing.'
                ),
                "C": (
                    'Rewrite all 4,000 programs from scratch in Node.js CAP before starting '
                    'the SUM conversion.'
                ),
                "D": (
                    'Apply mass-enabled Quick Fixes directly from the ATC Problems view in '
                    'ABAP Development Tools (ADT) in Eclipse, reviewing diffs and running '
                    'unit/regression tests afterward.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'ADT provides automated, mass-enabled Quick Fixes for many common S/4HANA '
                'simplification and HANA-readiness patterns (including `KONV` -> '
                '`PRCD_ELEMENTS`, `VBUK`/`VBUP` redirection, `MATNR` field lengths, and `ORDER '
                'BY` fixes), dramatically cutting remediation time and human error.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A customer has completed its technical brownfield conversion to SAP S/4HANA '
                'Cloud Private Edition 2023 so all mandatory `S4HANA_READINESS_2023` errors '
                'are resolved and Production is live. The CIO now wants a phased clean-core '
                'remediation roadmap to move legacy custom code up from Clean Core Levels D '
                "and C toward Levels B and A. Which approach aligns with SAP's post-conversion "
                'clean core guidance?'
            ),
            "options": {
                "A": (
                    'Assume the system is already fully clean-core compliant because passing '
                    'the `S4HANA_READINESS_2023` variant guarantees Level A adherence across '
                    'legacy code.'
                ),
                "B": (
                    'Freeze all functional business enhancements in DEV for 18 months until '
                    '100% of legacy ECC custom reports are rewritten from scratch into ABAP '
                    'Cloud.'
                ),
                "C": (
                    'Run ATC Clean Core checks with the Private Edition Cloudification '
                    'Repository to classify code across Levels A–D, eliminate Level D first, '
                    'and modernize selectively.'
                ),
                "D": (
                    'Delete the Simplification Database from ATC after conversion because '
                    'clean-core governance checks apply exclusively to S/4HANA Cloud Public '
                    'Edition.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Passing `S4HANA_READINESS` only guarantees the code runs on S/4HANA—not that '
                'it is clean-core compliant. Post-conversion remediation uses ATC Clean Core '
                'checks (Usage of APIs + Allowed Enhancement Technologies) with the Private '
                'Edition Cloudification Repository to prioritize removing Level D risks first '
                'and progressively modernizing high-value code.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'During an ECC-to-S/4HANA conversion readiness assessment, a functional team '
                'notices that a Z-program still passes functional testing even though it reads '
                'table `BSEG` and `COEP` via compatibility views in S/4HANA. Why does the '
                'Custom Code Migration Guide still flag custom code writing directly to '
                'compatibility views or relying on deprecated tables as a high-priority '
                'remediation item?'
            ),
            "options": {
                "A": (
                    'Compatibility views are read-only redirection layers (such as onto '
                    '`ACDOCA`); direct writes fail immediately, performance lags, and SAP '
                    'plans to retire them.'
                ),
                "B": (
                    'Compatibility views exist only in the DEV and QAS conversion sandboxes '
                    'and are automatically dropped by SUM before the Production system is '
                    'opened to users.'
                ),
                "C": (
                    'Reading any compatibility view in S/4HANA triggers an automatic '
                    'indirect-access license audit surcharge under RISE with SAP Private '
                    'Edition contracts.'
                ),
                "D": (
                    'Compatibility views return empty result sets whenever IS-Oil industry '
                    'business functions are activated alongside Universal Journal on S/4HANA '
                    '2023.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'S/4HANA compatibility views preserve read compatibility for legacy queries '
                'during conversion, but direct writes fail, joins bypass Universal Journal '
                "(`ACDOCA`) optimizations, and SAP's clean-core roadmap phases out reliance on "
                'compatibility views in favor of released CDS views (such as '
                '`I_JournalEntryItem`).'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                "An ABAP lead downloads the 'Custom Code Migration Guide for SAP S/4HANA 2020' "
                'from an older project folder to plan a conversion to SAP S/4HANA Cloud '
                'Private Edition 2023. Why is relying on a mismatched release version of the '
                'Custom Code Migration Guide a significant project risk?'
            ),
            "options": {
                "A": (
                    'The 2020 guide applies solely to S/4HANA Cloud Public Edition greenfield '
                    'setups and omits all brownfield SUM conversion and remote ATC procedures.'
                ),
                "B": (
                    'Simplification items, ATC check variants, ADT quick-fix coverage, '
                    'on-stack ABAP Cloud (2022+), and Clean Core checks evolve substantially '
                    'across S/4HANA releases.'
                ),
                "C": (
                    'SCMON and SUSG were completely retired in S/4HANA 2023 and replaced by '
                    'SAP Cloud ALM Synthetic User Monitoring for custom-code usage scoping.'
                ),
                "D": (
                    'S/4HANA 2023 discontinued remote ATC checks for custom code migration and '
                    'requires local manual inspection inside classic transaction `SE80`.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Each S/4HANA release introduces updated Simplification Database content, new '
                'ATC check variants, expanded ADT quick fixes, and (from 2022+ onward) '
                'on-stack ABAP Cloud and clean-core remediation paths. Teams must always align '
                'their guide and Simplification DB with the exact target release (e.g., '
                '2022/2023).'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A company ran SCMON on ECC Production for only two weeks in March before '
                'extracting a SUSG snapshot to decide which custom Z-programs to delete during '
                'its S/4HANA conversion. The program director pushes to proceed immediately '
                "with deleting all 3,200 'unused' objects during SUM. What critical risk must "
                'the migration architect raise?'
            ),
            "options": {
                "A": (
                    'SCMON logs only background batch jobs scheduled in `SM36` and completely '
                    'ignores interactive dialog transactions, OData calls, and RFC executions.'
                ),
                "B": (
                    'SUSG usage snapshots collected in March expire after 30 days and cannot '
                    'be imported into the Custom Code Migration app during a later conversion '
                    'quarter.'
                ),
                "C": (
                    'A two-week window misses quarterly tax filings, annual statutory closing, '
                    'and periodic shutdown reports; premature deletion risks breaking vital '
                    'cyclic jobs.'
                ),
                "D": (
                    'Deleting unused custom Z-reports through the SUM deletion transport also '
                    'drops the standard SAP database tables referenced inside those reports.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Reliable usage scoping requires collecting SCMON/SUSG data across a full '
                'business cycle (ideally 12+ months, covering quarter-end, year-end, and '
                'periodic regulatory runs) plus functional sign-off and archival backup (such '
                'as abapGit or transport copies) before deleting unused code.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'During SPAU adjustment after converting an ECC IS-Oil landscape to S/4HANA '
                '2023, an ABAP team finds 45 historical modifications to standard SAP programs '
                'and 18 implicit enhancements that directly update SAP tables. To prevent '
                'carrying Level D technical debt into future upgrades, what is the best '
                'remediation strategy during and immediately after SPAU?'
            ),
            "options": {
                "A": (
                    "Select 'Adopt Modification' across all 45 SPAU objects immediately to "
                    'preserve identical ECC runtime behavior without conducting functional gap '
                    'reviews.'
                ),
                "B": (
                    'Review each modification with functional owners, reset obsolete ones to '
                    'standard in SPAU, and replace genuinely needed logic with released BAdIs '
                    'or clean-core APIs.'
                ),
                "C": (
                    'Move all 45 standard modifications into implicit enhancements at the end '
                    'of SAP subroutines, since implicit enhancements are rated Clean Core '
                    'Level A.'
                ),
                "D": (
                    'Leave all 45 SPAU items unresolved in amber status so future S/4HANA '
                    'Feature Package Stacks automatically skip overwriting those modified SAP '
                    'programs.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Both direct SAP modifications and implicit enhancements are Clean Core Level '
                'D. System conversion is the ideal opportunity to reset obsolete modifications '
                'to standard in SPAU and re-implement genuinely needed gaps via released BAdIs '
                'or clean-core extensions.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An ECC-to-S/4HANA migration program has 600 legacy custom reports that read '
                'customer-specific Z-tables and standard SD/MM tables. The architect sets up a '
                'central ATC server running both `S4HANA_READINESS_2023` and the Clean Core '
                'check variant (using the Private Edition Cloudification Repository). How '
                'should the team use these two check variants differently across the '
                'conversion timeline?'
            ),
            "options": {
                "A": (
                    'Block the S/4HANA technical conversion go-live completely until every '
                    'legacy ECC custom report reaches zero Clean Core Level B, C, and D '
                    'findings.'
                ),
                "B": (
                    'Run only the Clean Core check variant before system conversion because it '
                    'already supersedes all Simplification Database functional readiness '
                    'checks.'
                ),
                "C": (
                    'Execute `S4HANA_READINESS_2023` exclusively on new ABAP Cloud packages '
                    'and restrict the Clean Core check variant strictly to SAP standard '
                    'packages.'
                ),
                "D": (
                    'Treat `S4HANA_READINESS_2023` errors as mandatory conversion blockers, '
                    'while using Clean Core checks as a legacy KPI and strict transport gate '
                    'for new code.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Separating mandatory technical conversion blockers (`S4HANA_READINESS`) from '
                'progressive clean-core modernization (`Clean Core` / `ABAP_CLOUD_READINESS`) '
                'keeps the conversion timeline achievable while stopping new technical debt '
                'via transport gates on newly created developments.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A custom ECC interface writes operational parameters into `TVARVC`, logs '
                'processing messages via classic `BAL_LOG_CREATE`/`BAL_LOG_MSG_ADD` function '
                'modules, and runs via a classic SM36 batch job. During post-conversion '
                'clean-core modernization to ABAP Cloud on S/4HANA Cloud Private Edition 2023, '
                'which target replacement stack brings all three components to Clean Core '
                'Level A?'
            ),
            "options": {
                "A": (
                    'Replace `TVARVC` with a RAP Business Configuration Maintenance Object, '
                    'replace classic BAL calls with the released `CL_BALI_*` application log '
                    'APIs, and migrate SM36 execution to an Application Job Catalog Entry and '
                    'Template.'
                ),
                "B": (
                    'Keep `TVARVC` and SM36 unchanged, and wrap `BAL_LOG_CREATE` in an '
                    'implicit enhancement inside standard program `RSBTCRTE`.'
                ),
                "C": (
                    'Move `TVARVC` parameters into hardcoded ABAP constants, write logs to a '
                    "custom Z-table via `INSERT`, and trigger execution from a user's browser."
                ),
                "D": (
                    'Deploy the classic ECC program unmodified into SAP BTP ABAP environment '
                    '(Steampunk), where `TVARVC`, `BAL_*`, and SM36 are natively supported.'
                ),
            },
            "correct": 'A',
            "explanation": (
                "Moving legacy batch interfaces to Clean Core Level A uses SAP's released ABAP "
                'Cloud replacements: Business Configuration Maintenance Objects for parameter '
                'tables, `CL_BALI_*` for structured application logging, and Application Job '
                'Catalogs/Templates for scheduled background processing.'
            ),
        },
    ],
    "2.9": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An organization with a strong ABAP engineering team wants to build a '
                'decoupled, side-by-side partner-portal backend on SAP BTP that integrates '
                'with both its S/4HANA Cloud Private Edition ERP and a non-SAP terminal '
                'management system, without touching the ERP upgrade lifecycle. Which SAP BTP '
                'runtime enables the team to leverage its ABAP and RAP skills natively as a '
                'Platform-as-a-Service?'
            ),
            "options": {
                "A": (
                    'SAP BTP Neo environment running classic ABAP 7.50 NetWeaver instances '
                    'with SAP GUI access.'
                ),
                "B": (
                    'SAP Integration Suite Cloud Integration, which natively compiles and '
                    'hosts ABAP RAP business objects inside iFlows.'
                ),
                "C": (
                    'Embedded Steampunk inside S/4HANA Private Edition, because SAP BTP does '
                    'not offer a standalone ABAP runtime.'
                ),
                "D": (
                    "SAP BTP, ABAP environment ('Steampunk'), which provides a cloud-managed "
                    'ABAP Cloud PaaS with RAP, ADT in Eclipse, and its own SAP HANA Cloud '
                    'persistence.'
                ),
            },
            "correct": 'D',
            "explanation": (
                "SAP BTP, ABAP environment ('Steampunk') is SAP's dedicated ABAP PaaS on BTP "
                'for side-by-side extensions, multi-tenant SaaS solutions, and central ATC '
                'hubs. It runs strictly on the ABAP Cloud development model using RAP and ADT '
                'in Eclipse.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                "A developer newly provisioned with an SAP BTP, ABAP environment ('Steampunk') "
                'service instance asks the Basis team for the SAP GUI logon entry and `SE80` '
                'authorizations to start creating tables and classes. Why can the Basis team '
                'not provide SAP GUI access?'
            ),
            "options": {
                "A": (
                    'SAP BTP, ABAP environment has no classic SAP GUI or Dynpro runtime; all '
                    'development and system administration are performed via ABAP Development '
                    'Tools (ADT) in Eclipse and SAP Fiori administration apps.'
                ),
                "B": (
                    'SAP GUI access is only disabled on trial accounts and becomes available '
                    'automatically once the subaccount switches to a paid CPEA plan.'
                ),
                "C": (
                    "SAP GUI requires installing SAP Cloud Connector on the developer's laptop "
                    'before `SE80` can connect to Steampunk.'
                ),
                "D": (
                    'All Steampunk development must be performed inside SAP Business '
                    'Application Studio because Eclipse ADT is only for on-premise systems.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'SAP BTP, ABAP environment is a cloud-native ABAP PaaS with no SAP GUI, '
                'classic Dynpro, or Web Dynpro support. Developers connect exclusively through '
                'ADT in Eclipse using a service key or browser-based SSO, while administrators '
                'manage the tenant through Fiori launchpad apps.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'During an ECC-to-S/4HANA conversion program, the client does not want to '
                'provision and patch a dedicated on-premise NetWeaver/S/4HANA server solely to '
                'act as the central ATC and Custom Code Migration check system. How can SAP '
                "BTP, ABAP environment ('Steampunk') fulfill this role?"
            ),
            "options": {
                "A": (
                    'Steampunk automatically replicates the full ECC production database into '
                    'BTP HANA Cloud and executes the SUM conversion inside Cloud Foundry.'
                ),
                "B": (
                    'Steampunk can be provisioned rapidly as a central ATC hub hosting the '
                    'Custom Code Migration app, connecting via Cloud Connector RFC to analyze '
                    'ECC remotely.'
                ),
                "C": (
                    'Steampunk cannot serve as a remote ATC check system because BTP ABAP '
                    'environment lacks outbound RFC connectivity to on-premise ECC landscapes.'
                ),
                "D": (
                    'Steampunk analyzes only Node.js and Java repositories, so ECC ABAP code '
                    'must first be transpiled into CAP before running simplification checks.'
                ),
            },
            "correct": 'B',
            "explanation": (
                "One of SAP's flagship use cases for SAP BTP, ABAP environment is serving as a "
                'low-maintenance, always-up-to-date central ATC check system hosting the '
                'Custom Code Migration app and performing remote RFC code checks against ECC '
                'or S/4HANA systems through Cloud Connector.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An ABAP team is building a side-by-side RAP extension in SAP BTP, ABAP '
                'environment that must invoke a released RFC-enabled function module on an '
                'on-premise S/4HANA Cloud Private Edition system. What exact connectivity and '
                'development artifacts are required on the Steampunk side?'
            ),
            "options": {
                "A": (
                    'Create an SM59 Type 3 RFC destination inside Steampunk using SAP GUI and '
                    'call the function module with classic `CALL FUNCTION ... DESTINATION '
                    "'S4H'`."
                ),
                "B": (
                    'Open port 3300 directly on the corporate internet firewall and hardcode '
                    'the S/4HANA IP address and password inside the Steampunk ABAP class.'
                ),
                "C": (
                    'Configure RFC exposure in Cloud Connector, create a Communication System '
                    'and Communication Arrangement (e.g., outbound RFC scenario) in Steampunk, '
                    'and generate a Service Consumption Model (RFC) in ADT to invoke via '
                    '`CL_RFC_DESTINATION_PROVIDER`.'
                ),
                "D": (
                    "Upload the S/4HANA function module's source code into Steampunk via "
                    'abapGit so it runs locally against S/4HANA database tables.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Outbound RFC from SAP BTP, ABAP environment to an on-premise/Private Edition '
                'system uses SAP Cloud Connector, a Communication System + Communication '
                "Arrangement in Steampunk's Fiori apps, an ADT Service Consumption Model "
                '(RFC), and `CL_RFC_DESTINATION_PROVIDER` to obtain the managed destination '
                'safely.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A developer building a RAP service in SAP BTP, ABAP environment wants to '
                'expose an OData V4 Web API so an external SAP Integration Suite iFlow can '
                'create inspection records in Steampunk. After creating the Service Definition '
                'and Service Binding (OData V4 - Web API) in ADT, the external iFlow receives '
                'HTTP 403 Forbidden. Which Steampunk configuration triad is required to '
                'authorize inbound API access?'
            ),
            "options": {
                "A": (
                    'Create a Communication Scenario wrapping the inbound service in ADT, then '
                    'configure a Communication User, Communication System, and Communication '
                    'Arrangement in the Steampunk Fiori apps.'
                ),
                "B": (
                    'Assign the `SAP_ALL` profile to an anonymous SICF service node in '
                    'transaction SICF.'
                ),
                "C": (
                    'Add the Integration Suite IP address to the Steampunk HANA Cloud '
                    'allow-list and disable OAuth authentication on the service binding.'
                ),
                "D": (
                    'Create a PFCG role with transaction code `/IWFND/MAINT_SERVICE` and '
                    'assign it to the Integration Suite technical user.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'In SAP BTP, ABAP environment, inbound API access is governed exclusively by '
                'the Communication Management framework: an ADT Communication Scenario '
                'declares the inbound service, and an administrator activates access by '
                'linking a Communication User and Communication System via a Communication '
                'Arrangement.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An ABAP team is comparing source-code lifecycle management in SAP BTP, ABAP '
                "environment ('Steampunk') against their familiar S/4HANA Private Edition CTS "
                'workflow. How are custom developments structured and promoted between DEV, '
                'QAS, and PRD Steampunk instances?'
            ),
            "options": {
                "A": (
                    'Developments are exported as `.cofile` and `.data` OS files from the '
                    'Steampunk Linux host and copied manually into `/usr/sap/trans` of the '
                    'Production instance.'
                ),
                "B": (
                    'Steampunk does not support multi-tier DEV/QAS/PRD landscapes; teams '
                    'develop, test, and run business users inside one shared Production '
                    'Steampunk tenant.'
                ),
                "C": (
                    'Developments must be packaged into custom Docker container images and '
                    'deployed to Production using SAP BTP Kyma Helm charts and `kubectl` '
                    'manifests.'
                ),
                "D": (
                    'Developments live in Git-backed Software Components via the Manage '
                    'Software Components app (gCTS) for branch/pull promotion, with abapGit '
                    'for sample imports.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'SAP BTP, ABAP environment uses Git-based Software Components (Manage Software '
                'Components app / gCTS) to version and transport ABAP Cloud code across DEV, '
                'QAS, and PRD instances, while abapGit can also be used for importing '
                'community or SAP-samples repositories.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A Basis administrator is provisioning a production SAP BTP, ABAP environment '
                'instance inside a Cloud Foundry space for a new side-by-side extension. Which '
                'capacity and sizing units must be entitled in the BTP subaccount before '
                'creating the ABAP system instance?'
            ),
            "options": {
                "A": (
                    'Only Cloud Foundry application memory (in MB), because Steampunk shares '
                    'the Cloud Foundry buildpack memory pool with Node.js apps.'
                ),
                "B": (
                    'ABAP Compute Units (ACUs) and HANA Compute Units (HCUs) under the ABAP '
                    'environment service plan, along with the target service plan and initial '
                    'administrator email.'
                ),
                "C": (
                    'The number of classic SAP GUI dialog work processes and OS swap space on '
                    "the customer's on-premise VMware cluster."
                ),
                "D": (
                    'Kyma worker-node vCPUs and persistent volume claims configured via '
                    '`kubectl`.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'SAP BTP, ABAP environment is sized and metered independently using ABAP '
                'Compute Units (ACUs) for the ABAP runtime and HANA Compute Units (HCUs) for '
                'its dedicated SAP HANA Cloud persistence, assigned as subaccount entitlements '
                'before instance creation.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An ABAP developer has finished creating a RAP Fiori Elements application '
                'inside SAP BTP, ABAP environment and wants business users to access it from '
                'the Fiori launchpad with proper role-based permissions. How is end-user '
                'authorization modeled in Steampunk?'
            ),
            "options": {
                "A": (
                    'Create a classic PFCG composite role in SAP GUI and assign transaction '
                    '`SU01` profiles to each business user.'
                ),
                "B": (
                    "Assign the developer's ADT service key JSON directly to every business "
                    'user browser session.'
                ),
                "C": (
                    'Create an IAM App in ADT referencing the service binding, link it to a '
                    'Business Catalog, and assign that Business Catalog to a Business Role in '
                    'the Maintain Business Roles Fiori app.'
                ),
                "D": (
                    'Disable authorization checks on the RAP Behavior Definition because BTP '
                    'subaccount login already grants unrestricted data access.'
                ),
            },
            "correct": 'C',
            "explanation": (
                "Unlike S/4HANA Private Edition's PFCG model, SAP BTP, ABAP environment uses "
                'the cloud IAM model: developers bundle services and restriction types into '
                'IAM Apps and Business Catalogs in ADT, and administrators assign those '
                'catalogs to Business Roles for end users.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise architect is evaluating whether a new hydrocarbon-trading '
                'analytics and partner-bidding workbench should be built in on-stack ABAP '
                'Cloud (embedded Steampunk inside S/4HANA Cloud Private Edition) or '
                'side-by-side in SAP BTP, ABAP environment (Steampunk). The workbench serves '
                '800 external counterparties, requires quarterly independent release cycles, '
                'and aggregates data from both S/4HANA and a third-party market feed. Which '
                'architecture is superior and why?'
            ),
            "options": {
                "A": (
                    'Side-by-side in SAP BTP, ABAP environment (or CAP), because it decouples '
                    'external counterparty access, independent scaling, and multi-system data '
                    'aggregation from the S/4HANA ERP core and avoids licensing 800 external '
                    'users directly in the ERP.'
                ),
                "B": (
                    'On-stack embedded Steampunk inside S/4HANA Private Edition, because '
                    'external counterparties should log directly into the production ERP '
                    'database for bidding.'
                ),
                "C": (
                    'Key-user Custom Business Objects in S/4HANA, because they natively '
                    'federate third-party market feeds and support public anonymous bidding.'
                ),
                "D": (
                    'Classic SE80 Web Dynpro ABAP inside S/4HANA, because BTP ABAP environment '
                    'cannot consume external REST market feeds.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'External-facing, multi-system, independently scaled workloads belong '
                'side-by-side on SAP BTP (ABAP environment or CAP). Keeping them outside the '
                'ERP isolates security boundaries, simplifies external user identity '
                'management, and decouples release cadence from S/4HANA.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A Steampunk side-by-side RAP application needs to read S/4HANA Cloud Private '
                'Edition Product Master data on demand without replicating the full table into '
                'BTP HANA Cloud. The S/4HANA system exposes the released OData V2/V4 Product '
                'API through SAP Cloud Connector. Which RAP pattern in SAP BTP, ABAP '
                'environment enables live remote reads within a Fiori Elements app?'
            ),
            "options": {
                "A": (
                    'Create a local HANA Smart Data Access virtual table pointing directly to '
                    "S/4HANA's internal `MARA` database table over raw TCP port 30015."
                ),
                "B": (
                    'Schedule a classic ABAP report calling `RFC_READ_TABLE` to dump `MARA` '
                    'rows into an application-server flat file every minute for Steampunk '
                    'polling.'
                ),
                "C": (
                    'Create a Custom Business Configuration table in Steampunk and require '
                    'business analysts to upload manual CSV product extracts from S/4HANA each '
                    'morning.'
                ),
                "D": (
                    'Generate a Service Consumption Model from the OData EDMX and bind it to a '
                    'CDS Custom Entity (`IF_RAP_QUERY_PROVIDER`) calling S/4HANA via '
                    'Communication Arrangement.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'In RAP on Steampunk, live remote OData consumption is modeled cleanly via an '
                'ADT Service Consumption Model paired with a CDS Custom Entity implemented by '
                '`IF_RAP_QUERY_PROVIDER`, fetching data securely through a Communication '
                'Arrangement and Cloud Connector.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An SAP BTP, ABAP environment instance receives automated quarterly SAP '
                'platform upgrades (such as 2508, 2511, 2602) without customer-managed '
                "downtime windows like Private Edition. How does SAP ensure that a customer's "
                'Steampunk custom RAP applications do not break during these automatic '
                'quarterly cloud upgrades?'
            ),
            "options": {
                "A": (
                    "SAP manually tests every customer's custom Z-classes in a clone tenant "
                    'before rolling out each quarterly upgrade.'
                ),
                "B": (
                    'Customer objects are automatically frozen on an older ABAP kernel version '
                    'permanently while SAP objects upgrade separately.'
                ),
                "C": (
                    'Steampunk enforces the ABAP Cloud language version strictly, allowing '
                    'custom code to consume only SAP C1-released stable APIs and extension '
                    'contracts, guaranteeing binary and behavioral upgrade stability.'
                ),
                "D": (
                    'Customers can disable quarterly upgrades indefinitely in the BTP Cockpit '
                    'until they finish manual SPAU adjustments.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Because SAP BTP, ABAP environment strictly enforces ABAP Cloud and permits '
                'consumption only of released, lifecycle-stable APIs (C1/C0 contracts), SAP '
                'can upgrade the underlying platform automatically every quarter without '
                'requiring SPDD/SPAU adjustments or breaking customer extensions.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A company is considering purchasing an SAP BTP, ABAP environment instance '
                'purely to build tight, high-volume extensions to its single S/4HANA Cloud '
                'Private Edition 2023 IS-Oil system, where 90% of the logic joins local ERP '
                'tables and updates ERP documents synchronously. Why might the lead architect '
                'recommend on-stack embedded Steampunk instead of BTP ABAP environment for '
                'this specific workload?'
            ),
            "options": {
                "A": (
                    'SAP BTP, ABAP environment lacks support for RAP managed business objects, '
                    'draft handling, and Fiori Elements OData V4 UI service bindings.'
                ),
                "B": (
                    'Embedded Steampunk on S/4HANA 2022+ is already included in Private '
                    'Edition, avoids extra ACU/HCU costs and remote latency, and allows Level '
                    'B wrappers.'
                ),
                "C": (
                    'SAP BTP, ABAP environment is being retired in favor of SAP BTP Neo for '
                    'all RISE with SAP S/4HANA Cloud Private Edition customers.'
                ),
                "D": (
                    'Embedded Steampunk lets developers bypass ABAP Cloud language rules and '
                    'modify SAP standard IS-Oil code directly without triggering ATC findings.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'For tightly coupled ERP extensions on S/4HANA Cloud Private Edition 2022+, '
                "on-stack ABAP Cloud ('embedded Steampunk') eliminates remote network hops, "
                'avoids additional BTP ACU/HCU consumption, shares the ERP LUW, and supports '
                'controlled RAP640 wrappers when IS-Oil APIs are not yet C1-released.'
            ),
        },
    ],
    "2.10": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An ABAP development team adopting ABAP Cloud on S/4HANA Cloud Private Edition '
                'wants to accelerate delivery of new RAP applications, generate ABAP Unit '
                'tests, and understand undocumented legacy ECC programs faster. Which SAP AI '
                'capability embeds generative AI directly inside ABAP Development Tools (ADT) '
                'in Eclipse for these developer workflows?'
            ),
            "options": {
                "A": (
                    'SAP Joule for Developers (ABAP AI capabilities), which integrates '
                    'directly into ADT to provide ABAP code generation, code explanation, ABAP '
                    'Unit test generation, and RAP artifact scaffolding.'
                ),
                "B": (
                    'SAP Cloud Connector AI Proxy, which automatically rewrites ABAP code as '
                    'RFC packets pass through the corporate DMZ.'
                ),
                "C": (
                    'SAP Identity Provisioning Service (IPS), which generates ABAP CDS views '
                    'whenever new user groups are synced from Microsoft Entra ID.'
                ),
                "D": (
                    'Transaction SE38 Classic Pattern Generator, which connects directly to '
                    'public consumer chatbots without BTP entitlements.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'SAP Joule for Developers brings ABAP-specialized generative AI directly into '
                'ADT in Eclipse—supporting RAP artifact generation, code explanation, '
                'predictive code completion, and ABAP Unit test generation—tailored to ABAP '
                'Cloud best practices.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A consulting delivery lead is preparing a client proposal for an S/4HANA '
                'Cloud Private Edition 2022/2023 project and wants to commit in the Statement '
                'of Work that Joule for Developers will be active on Day 1 for all on-stack '
                'ABAP developers. What critical commercial and technical check must the lead '
                'verify before making that contractual commitment?'
            ),
            "options": {
                "A": (
                    'Verify that SAP GUI 7.60 is installed on every developer workstation, '
                    'since Joule for Developers runs solely inside SAP GUI.'
                ),
                "B": (
                    'Verify that the customer has disabled ATC Clean Core checks, because '
                    'Joule for Developers cannot operate when ATC is active.'
                ),
                "C": (
                    "Verify the customer's exact S/4HANA Cloud Private Edition release/FPS "
                    'eligibility, AI Units / Joule for Developers licensing entitlements, and '
                    'connectivity prerequisites before promising availability.'
                ),
                "D": (
                    'Verify that the customer has migrated off SAP HANA onto an Oracle '
                    'database, as Joule for Developers requires non-HANA persistence.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Joule for Developers (ABAP AI capabilities) depends on specific S/4HANA '
                'release/FPS support, BTP/AI licensing entitlements, and ADT/BTP setup. '
                'Consultants must always verify release compatibility and customer licensing '
                'on Private Edition before promising it in project commitments.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A newly onboarded ABAP developer inherits a 1,400-line legacy IS-Oil pricing '
                'include written fifteen years ago with minimal comments and cryptic variable '
                'names, and needs to document its business rules prior to clean-core '
                'refactoring. How does Joule for Developers in ADT help with this specific '
                'discovery task?'
            ),
            "options": {
                "A": (
                    'It deletes all uncommented lines automatically and replaces the include '
                    'with an empty released BAdI.'
                ),
                "B": (
                    'It executes the legacy report in Production with synthetic data to infer '
                    'its database updates.'
                ),
                "C": (
                    'It converts the ABAP include directly into a PowerPoint deck stored '
                    'inside SAP Cloud ALM without showing the developer the code.'
                ),
                "D": (
                    'Its Explain capability analyzes selected ABAP code blocks, classes, or '
                    'CDS views right inside ADT and produces structured natural-language '
                    'summaries of logic, data flow, and side effects.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'The Explain feature in Joule for Developers summarizes complex legacy ABAP '
                'logic, CDS views, and classes directly inside ADT, drastically reducing the '
                'archaeology time required during custom code migration and remediation.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An ABAP Cloud developer is starting a new managed RAP application in ADT to '
                'track fuel-station equipment calibrations. They want to use Joule for '
                'Developers to bootstrap the database table, interface/projection CDS views, '
                'behavior definition, and service binding quickly while maintaining enterprise '
                'quality standards. What is the recommended developer workflow?'
            ),
            "options": {
                "A": (
                    'Generate the RAP artifacts with Joule for Developers and immediately '
                    'release the transport to Production without syntax checks or testing.'
                ),
                "B": (
                    'Use Joule for Developers to scaffold the RAP data model, BDEF, and '
                    'initial behavior/unit tests from clear domain prompts, then review the '
                    'generated artifacts, refine business rules, and validate with ATC and '
                    'ABAP Unit.'
                ),
                "C": (
                    'Disable ABAP for Cloud Development on the package so Joule can generate '
                    'classic SE11 tables and Dynpro module pools instead of RAP.'
                ),
                "D": (
                    'Ask Joule for Developers to bypass authorization objects (`authorization '
                    'master`) so Fiori testing succeeds without PFCG roles.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Joule for Developers accelerates scaffolding of RAP artifacts and test '
                'harnesses, but human-in-the-loop engineering remains mandatory: developers '
                'must verify domain logic, authorization checks, ABAP Unit assertions, and ATC '
                'clean-core compliance before transporting.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A quality assurance lead on an S/4HANA Cloud Private Edition team notes that '
                'ABAP Unit test coverage on newly refactored ABAP Cloud classes is below 20% '
                'because developers skip writing test doubles for CDS views and SQL queries '
                'under tight sprint deadlines. How does Joule for Developers directly address '
                'this bottleneck?'
            ),
            "options": {
                "A": (
                    'It generates ABAP Unit test classes in ADT—including test methods, '
                    'assertions, and CDS/OSQL test-double scaffolding—for developers to review '
                    'and extend.'
                ),
                "B": (
                    'It disables ABAP Unit test execution in the central ATC transport release '
                    'gate so code-coverage dashboards automatically report 100% pass rates.'
                ),
                "C": (
                    'It replaces ABAP Unit completely with browser-recorded Selenium UI '
                    'scripts stored and executed inside SAP Build Work Zone.'
                ),
                "D": (
                    'It copies live Production HANA tables into DEV before every test run so '
                    'CDS and SQL test doubles are no longer required.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Joule for Developers includes dedicated ABAP Unit test generation in ADT, '
                'creating structured test methods, mocking/test-double scaffolding (such as '
                'CDS/OSQL test doubles), and assertions so teams can raise regression coverage '
                'rapidly.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'During a clean-core remediation sprint, an ABAP developer opens an ATC '
                "finding where legacy code uses classic `CALL FUNCTION 'NUMBER_GET_NEXT'` and "
                'direct table reads against `MARA`. How does combining ATC checks, the '
                'Cloudification Repository, and Joule for Developers streamline this '
                'custom-code migration workflow?'
            ),
            "options": {
                "A": (
                    'Joule for Developers edits the local Cloudification Repository metadata '
                    'to reclassify `MARA` and `NUMBER_GET_NEXT` as Clean Core Level A APIs.'
                ),
                "B": (
                    'Joule for Developers eliminates the need for ATC verification completely '
                    'because generative AI output is guaranteed to satisfy S/4HANA '
                    'simplification rules.'
                ),
                "C": (
                    'ATC converts legacy ABAP function calls into Python orchestration scripts '
                    'that Joule executes remotely on SAP AI Core during runtime.'
                ),
                "D": (
                    'ATC and the Cloudification Repository pinpoint exact released successors '
                    '(`CL_NUMBERRANGE_RUNTIME`, `I_Product`), while Joule explains code and '
                    'drafts fixes.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Deterministic governance tools (ATC + Cloudification Repository) provide '
                'authoritative classification and official released successors, while Joule '
                'for Developers accelerates code comprehension, refactoring drafts, and unit '
                'tests—giving teams both speed and deterministic verification.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An oil and gas enterprise with strict information-security policies asks why '
                'it should license SAP Joule for Developers (integrated with ADT) rather than '
                'allowing developers to paste proprietary IS-Oil ABAP source code into '
                'unmanaged public consumer AI web chats. What is the strongest technical and '
                'governance differentiator?'
            ),
            "options": {
                "A": (
                    'Public consumer chatbots cannot output valid ABAP syntax or CDS '
                    'annotations, whereas Joule for Developers is the only LLM trained on ABAP '
                    'keywords.'
                ),
                "B": (
                    'Joule for Developers operates under SAP enterprise data-privacy contracts '
                    '(no customer IP model training), is ABAP Cloud-grounded, and runs '
                    'natively in ADT.'
                ),
                "C": (
                    "Joule for Developers executes completely offline on the developer's local "
                    'laptop GPU with zero BTP or external cloud connectivity required.'
                ),
                "D": (
                    'Joule for Developers automatically encrypts all Z-package ABAP source '
                    'code in `SE80` so Basis administrators and auditors cannot inspect it.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Enterprise-grade SAP Joule for Developers provides SAP contractual data '
                'privacy (preventing IP leakage into public model training), specialized ABAP '
                'Cloud/RAP model grounding that reduces hallucinated unreleased APIs, and '
                'seamless ADT IDE context integration.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'In the learning path structure linking Track 1 and Track 2, an architect is '
                'guiding both ABAP developers and CAP/Fiori developers on how Joule for '
                "Developers supports their respective stacks. How do Joule's developer "
                'capabilities complement each other across ABAP Cloud and side-by-side BTP '
                'development?'
            ),
            "options": {
                "A": (
                    'Joule for Developers supports only ABAP Cloud inside Eclipse ADT and has '
                    'no corresponding generative AI capabilities in SAP Build Code for CAP or '
                    'Fiori.'
                ),
                "B": (
                    'Joule for Developers requires ABAP engineers to migrate all RAP services '
                    'into JavaScript CAP projects before AI code generation activates.'
                ),
                "C": (
                    'Joule for Developers spans both stacks—delivering ABAP/RAP AI assistance '
                    'in ADT and full-stack CAP/Fiori/SAPUI5 generation inside SAP Build Code.'
                ),
                "D": (
                    'Joule for Developers replaces SAP Business Accelerator Hub, SAP Cloud '
                    'Connector, and ADT code completion across both ABAP and CAP stacks.'
                ),
            },
            "correct": 'C',
            "explanation": (
                "Joule for Developers covers SAP's full extension spectrum: ABAP AI "
                'capabilities embedded in ADT for ABAP Cloud/RAP and full-stack CAP/Fiori '
                'generative development inside SAP Build Code—aligning Track 1 AI skills '
                'directly with Track 2 Clean Core and BTP workstreams.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'During a pilot of Joule for Developers on an S/4HANA Cloud Private Edition '
                '2023 system, a developer accepts an AI-suggested code snippet inside a '
                'Standard ABAP wrapper package that inadvertently calls an unreleased internal '
                'SAP function module (Clean Core Level C). Which layered control ensures such '
                'an AI-generated slip cannot reach Production undetected?'
            ),
            "options": {
                "A": (
                    'Rely solely on asking Joule in a follow-up chat prompt whether the '
                    'snippet is clean-core compliant, and skip static analysis.'
                ),
                "B": (
                    'Ban developers from using Joule for Developers on any package that calls '
                    'BAPIs.'
                ),
                "C": (
                    'Convert all Standard ABAP packages into key-user Custom Business Objects '
                    'every Friday evening.'
                ),
                "D": (
                    'Enforce ABAP for Cloud Development language version on core extension '
                    'packages plus mandatory ATC Clean Core transport release gates and peer '
                    'code review on wrapper packages.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Generative AI is probabilistic and can occasionally suggest non-released '
                'objects when working in Standard ABAP contexts. Deterministic guardrails—ABAP '
                'Cloud package language versions, mandatory ATC Clean Core transport checks, '
                'ABAP Unit tests, and peer reviews—must always remain the authoritative '
                'quality gate.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A development manager wants to measure whether rolling out Joule for '
                'Developers to 25 ABAP engineers on an S/4HANA Private Edition program '
                'actually delivers sustainable clean-core productivity rather than just faster '
                'code churn. Which KPI combination best evaluates real engineering impact?'
            ),
            "options": {
                "A": (
                    'Total raw lines of ABAP code generated per developer per day, regardless '
                    'of duplication or ATC findings.'
                ),
                "B": (
                    'Cycle time for RAP feature and remediation delivery paired with ABAP Unit '
                    'test coverage, first-pass ATC Clean Core pass rate, and post-release '
                    'defect escape rate.'
                ),
                "C": (
                    'Number of prompts submitted per developer per week, with bonuses tied to '
                    'maximizing prompt volume.'
                ),
                "D": (
                    'Reduction in the number of peer code reviews conducted before CTS '
                    'transport release.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Measuring raw lines of code or prompt counts incentivizes bloat. Meaningful '
                'AI engineering metrics balance delivery speed (cycle time) with quality and '
                'governance (first-pass ATC Clean Core pass rate, ABAP Unit coverage, and low '
                'defect escape rate).'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An ABAP team is modernizing 120 custom reports from ECC into CDS views and '
                'RAP Fiori Elements apps using Joule for Developers in ADT. Several developers '
                "report that vague prompts like 'convert this report to RAP' produce generic "
                'boilerplate that misses local CDS naming standards and released `I_*` view '
                'associations. How should the lead engineer improve output accuracy across the '
                'team?'
            ),
            "options": {
                "A": (
                    'Use structured prompts citing exact released `I_*` CDS views, package '
                    'naming rules, and incremental steps (model, BDEF, behavior, unit tests) '
                    'via shared templates.'
                ),
                "B": (
                    'Paste all 120 legacy ECC report sources into one combined prompt and '
                    'instruct Joule to overwrite every repository object in a single batch.'
                ),
                "C": (
                    'Disable ADT syntax completion and instruct developers to write generic '
                    'prompts without naming specific SAP tables, CDS views, or target '
                    'packages.'
                ),
                "D": (
                    'Restrict Joule strictly to generating header comments while forbidding '
                    'its use for CDS entities, behavior definitions, or ABAP Unit test '
                    'classes.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Decomposing work into focused steps and grounding prompts with exact released '
                '`I_*` CDS view names, domain rules, naming conventions, and incremental '
                'artifacts yields high-precision, clean-core-ready code that fits seamlessly '
                'into enterprise architecture.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A RISE with SAP Private Edition customer asks how Joule for Developers (ABAP '
                'AI capabilities) relates to the BTP Generative AI Hub (SAP AI Core) when '
                'designing an overall AI roadmap. How should the architect explain the '
                'boundary between the two?'
            ),
            "options": {
                "A": (
                    'Joule for Developers and Generative AI Hub are identical products; every '
                    'ABAP developer must code Python orchestration pipelines in AI Core to get '
                    'ADT help.'
                ),
                "B": (
                    'Generative AI Hub replaces Eclipse ADT completely so ABAP Cloud classes '
                    'and CDS views are authored inside the SAP AI Launchpad prompt editor.'
                ),
                "C": (
                    "Joule for Developers is SAP's turnkey embedded coding copilot in ADT and "
                    'Build Code, whereas Generative AI Hub on SAP AI Core powers custom '
                    'enterprise AI apps.'
                ),
                "D": (
                    'Joule for Developers runs exclusively on SAP BTP Kyma clusters, while '
                    'Generative AI Hub runs solely inside the on-premise S/4HANA HANA '
                    'database.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Joule for Developers is a ready-to-use SAP AI product embedded into developer '
                'IDEs (ADT, SAP Build Code) to accelerate coding, testing, and migration; '
                'Generative AI Hub on SAP AI Core is the extensible BTP foundation for '
                'building bespoke enterprise AI use cases with custom grounding, '
                'orchestration, and model governance.'
            ),
        },
    ],
    "2.11": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An ABAP enablement lead wants to run internal hands-on lab sessions using '
                "SAP's official GitHub workshop series "
                '(`SAP-samples/abap-platform-rap-workshops`) so the team can practice RAP '
                'basics and clean-core extensibility patterns. What system environment is '
                'required to execute the RAP100 and RAP6xx workshops?'
            ),
            "options": {
                "A": (
                    'An SAP ECC 6.0 EhP7 sandbox configured with classic SAP GUI 7.70, '
                    'transaction `SE80`, and Gateway Service Builder (`SEGW`) for OData V2.'
                ),
                "B": (
                    'An SAP S/4HANA 2022+ sandbox (including Private Edition 2022+) or an SAP '
                    'BTP, ABAP environment trial/dev system connected via ADT in Eclipse.'
                ),
                "C": (
                    'An SAP BTP Neo trial subaccount with SAP Web IDE Full-Stack and classic '
                    'HTML5 application hosting enabled for browser-based coding.'
                ),
                "D": (
                    'A standalone local Node.js environment with SQLite and SAP Business '
                    'Application Studio, requiring no ABAP runtime or Eclipse installation.'
                ),
            },
            "correct": 'B',
            "explanation": (
                "SAP's official RAP100 and RAP6xx workshops require an ABAP Cloud-capable "
                'system—specifically an SAP S/4HANA 2022+ sandbox (for Private Edition '
                'on-stack scenarios like RAP640) or an SAP BTP, ABAP environment trial/dev '
                'instance—accessed via ADT in Eclipse.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'Before jumping into advanced extensibility labs, a training coordinator wants '
                'junior ABAP developers to complete the foundational end-to-end RAP mission '
                'where they build a managed transactional SAP Fiori Elements Travel app with '
                'draft handling, validations, determinations, actions, and EML. Which SAP '
                'workshop in the series is specifically designed for this foundation?'
            ),
            "options": {
                "A": (
                    'RAP640, which focuses exclusively on creating Standard ABAP C1 wrappers '
                    'around missing classic SAP BAPIs in Private Edition systems.'
                ),
                "B": (
                    'RAP620, which concentrates strictly on decoupling multi-system BTP '
                    'side-by-side extensions and remote OData API consumption patterns.'
                ),
                "C": (
                    'RAP630, which assumes an already built extensible RAP Business Object and '
                    'skips foundational data-model and managed BO construction.'
                ),
                "D": (
                    'RAP100 (`SAP-samples/abap-platform-rap100`), which walks step by step '
                    'through building a managed transactional Fiori app with draft and EML.'
                ),
            },
            "correct": 'D',
            "explanation": (
                "RAP100 is SAP's foundational hands-on mission for building a complete "
                'transactional Fiori Elements application with RAP (CDS data model, managed '
                'BDEF, draft handling, actions, validations, determinations, and OData V4 UI '
                'service) on S/4HANA 2022+ or BTP ABAP environment.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An S/4HANA Cloud Private Edition 2023 enablement team is choosing one '
                'workshop from the RAP6xx extensibility series to teach developers how to '
                'handle IS-Oil scenarios where an official C1-released ABAP Cloud API does not '
                'yet exist and a classic SAP API (Level B) must be safely wrapped for '
                'consumption in ABAP Cloud. Which workshop in the RAP6xx series directly '
                'teaches this pattern?'
            ),
            "options": {
                "A": (
                    'RAP640, which demonstrates building ABAP Cloud extensions for S/4HANA '
                    'Cloud Private Edition (2022+) and mitigating missing released APIs via C1 '
                    'wrappers.'
                ),
                "B": (
                    'RAP100, which uses pre-delivered flight reference tables and released CDS '
                    'views exclusively without any classic BAPI wrapper architecture.'
                ),
                "C": (
                    'RAP620, which runs strictly inside SAP BTP ABAP environment where '
                    'Standard ABAP packages and on-stack classic BAPIs do not exist.'
                ),
                "D": (
                    'RAP630, which teaches field, node, and behavior extensions on RAP '
                    'Business Objects that SAP has already released under contract C0.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'RAP640 is purpose-built for SAP S/4HANA Cloud Private Edition (2022+) '
                'developers, demonstrating the clean-core wrapper pattern (isolating classic '
                'APIs in a Standard ABAP package and exposing them via C1 contracts to ABAP '
                'Cloud RAP apps) when released Level A APIs are not yet available.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A curriculum architect is mapping the four core RAP6xx extensibility '
                'workshops (RAP610, RAP620, RAP630, RAP640) to different engineering roles on '
                'an S/4HANA + BTP program. Which mapping accurately reflects the focus of '
                'RAP610, RAP620, and RAP630?'
            ),
            "options": {
                "A": (
                    'RAP610 covers BTP Cloud Foundry Node.js CAP; RAP620 covers SAP GUI Dynpro '
                    'migration; RAP630 covers Cloud Connector TLS setup.'
                ),
                "B": (
                    'RAP610 covers key-user Adapt UI; RAP620 covers SPDD/SPAU adjustments; '
                    'RAP630 covers SAP Cloud ALM job monitoring.'
                ),
                "C": (
                    'RAP610 covers on-stack ABAP Cloud extensions for S/4HANA; RAP620 covers '
                    'side-by-side ABAP Cloud extensions on SAP BTP; RAP630 covers RAP BO '
                    'extensibility (field, node, and behavior extensions).'
                ),
                "D": (
                    'RAP610, RAP620, and RAP630 are identical copies of RAP100 targeting '
                    'S/4HANA 2021, 2022, and 2023 respectively.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'The RAP6xx series covers distinct extensibility architectures: RAP610 for '
                'on-stack ABAP Cloud S/4HANA extensions, RAP620 for side-by-side extensions on '
                'SAP BTP ABAP environment, RAP630 for extending extensible RAP Business '
                'Objects, and RAP640 for Private Edition missing-API mitigation.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'During an internal lab based on RAP630 (RAP extensibility), participants are '
                'asked to extend an existing managed RAP Business Object with an extra '
                'database field, expose it in the projection CDS view and Fiori UI metadata '
                'extension, and add a custom validation without modifying the original BO '
                'package. Which technical mechanism from RAP630 makes this upgrade-safe?'
            ),
            "options": {
                "A": (
                    "Opening the original BO's behavior implementation pool in transaction "
                    '`SE24` and inserting implicit enhancement blocks at the end of validation '
                    'methods.'
                ),
                "B": (
                    'Releasing the base BO under C0 with `extensible` clauses and extension '
                    'includes so separate `extend view entity` and `extend behavior` objects '
                    'plug in cleanly.'
                ),
                "C": (
                    'Cloning the entire original RAP package into a parallel customer '
                    'Z-namespace and manually merging SAP upgrade notes into the cloned copy.'
                ),
                "D": (
                    'Deploying a native SAP HANA database trigger directly against the '
                    'persistence table to reject invalid rows immediately after OData commits.'
                ),
            },
            "correct": 'B',
            "explanation": (
                "RAP630 demonstrates SAP's clean-core RAP extensibility framework: the base BO "
                'declares extension points and is released under contract C0 (Extend), '
                'enabling separate CDS view extensions, metadata extensions, DDIC extension '
                'includes, and BDEF behavior extensions without modifying original objects.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A developer running the RAP620 (side-by-side extension on SAP BTP ABAP '
                'environment) workshop needs their BTP RAP application to fetch live product '
                'or business-partner details from a simulated S/4HANA OData service and react '
                'to remote data changes. Which key side-by-side integration technique is '
                'practiced in RAP620?'
            ),
            "options": {
                "A": (
                    'Consuming remote OData APIs via a Service Consumption Model, CDS Custom '
                    'Entities (`IF_RAP_QUERY_PROVIDER`), and managed outbound communication '
                    'destinations.'
                ),
                "B": (
                    'Running direct Open SQL `SELECT` joins across an open database link from '
                    'BTP HANA Cloud straight into S/4HANA internal persistence tables.'
                ),
                "C": (
                    'Executing transaction `S_ATO_SETUP` inside SAP BTP ABAP environment to '
                    'attach a key-user append structure onto S/4HANA table `VBAK`.'
                ),
                "D": (
                    'Scheduling a nightly S/4HANA spool job that emails CSV product extracts '
                    'to Steampunk administrators for manual table uploads.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'RAP620 focuses on side-by-side ABAP Cloud architecture on BTP: decoupling '
                'from the ERP core by consuming released remote OData services via Service '
                'Consumption Models, Custom Entities, and managed outbound communication '
                'destinations.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'While preparing a 2-day internal hands-on boot camp based on RAP640 on an '
                'S/4HANA Cloud Private Edition 2023 sandbox, the instructor realizes all 12 '
                'trainees will create wrappers and RAP objects in the same shared system. What '
                'lab setup discipline prevents trainees from colliding on DDIC objects, C1 '
                'release states, and OData V4 service bindings?'
            ),
            "options": {
                "A": (
                    'Have all 12 trainees edit the exact same shared package, table names, and '
                    'service bindings simultaneously to stress-test SAP enqueue locks.'
                ),
                "B": (
                    'Disable CTS transport recording globally on the sandbox and schedule an '
                    "hourly cleanup script that deletes every trainee's repository objects."
                ),
                "C": (
                    'Log all 12 trainees into Eclipse ADT using one shared `DEVELOPER` account '
                    'so the sandbox tracks all lab modifications under a single session.'
                ),
                "D": (
                    'Assign each trainee a unique numeric suffix (`###`), individual ADT '
                    'credentials, and paired ABAP Cloud plus Standard ABAP packages matching '
                    'RAP640.'
                ),
            },
            "correct": 'D',
            "explanation": (
                "Following SAP's workshop convention of unique group IDs (`###`), individual "
                'user IDs, and paired packages (one `ABAP for Cloud Development` package and '
                'one `Standard ABAP` wrapper package per trainee) avoids object locks and lets '
                'every participant practice C1 release contracts independently.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'In a RAP640 lab exercise on S/4HANA 2023, a trainee builds a managed RAP BO '
                'with `with unmanaged save` (or additional save) to invoke a C1-released '
                'wrapper around a classic S/4HANA BAPI, and also needs to read classic '
                'configuration data that has no released `I_*` CDS view yet. How does RAP640 '
                'handle missing read-only released CDS views alongside missing write APIs?'
            ),
            "options": {
                "A": (
                    'Switch the RAP projection CDS view and service binding to Standard ABAP '
                    'so the Fiori Elements UI can query unreleased classic SAP tables '
                    'directly.'
                ),
                "B": (
                    'Replicate the classic configuration table into SAP BTP HANA Cloud via '
                    'manual CSV exports prior to every transactional lookup in the lab.'
                ),
                "C": (
                    'Create a Standard ABAP wrapper CDS view or class in the wrapper package, '
                    "release it with C1 ('Use in Cloud Development'), and consume it from ABAP "
                    'Cloud.'
                ),
                "D": (
                    'Bypass ABAP CDS modeling completely and execute raw HANA SQLScript via '
                    'native `EXEC SQL` statements inside the ABAP Cloud behavior pool.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'The RAP640 mitigation approach applies symmetrically to both reads and '
                'writes: unreleased classic tables or views can be encapsulated in a '
                'controlled Standard ABAP wrapper CDS view/class released with C1 for '
                'system-internal ABAP Cloud use, keeping the main RAP stack strictly at ABAP '
                'Cloud.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An ABAP architect is completing the RAP610 (on-stack ABAP Cloud extension for '
                'S/4HANA) workshop and notices it demonstrates calling a released SAP RAP '
                'Business Object (such as `I_SalesOrderTP` or `I_PurchaseOrderTP`) via Entity '
                'Manipulation Language (`MODIFY ENTITIES OF ...`) rather than classic BAPIs. '
                'Why is local EML consumption of released SAP RAP BOs superior to classic '
                'BAPIs in Private Edition 2022+?'
            ),
            "options": {
                "A": (
                    'Local EML automatically bypasses all SAP authorization objects and field '
                    'validation rules to maximize bulk insert throughput in Private Edition.'
                ),
                "B": (
                    'Local EML consumes released Clean Core Level A RAP BO interfaces natively '
                    'with compile-time typing, structured `failed`/`reported` messages, and '
                    'shared LUW.'
                ),
                "C": (
                    'Local EML automatically routes every transactional call out through SAP '
                    'Cloud Connector so SAP BTP validates orders before database commit.'
                ),
                "D": (
                    'Local EML runs identically on SAP ECC 6.0 EhP7 without requiring a system '
                    'conversion to S/4HANA 2022+ or ABAP Cloud packages.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Consuming SAP-released RAP Business Objects via EML (`READ ENTITIES` / '
                '`MODIFY ENTITIES`) is the Clean Core Level A standard in S/4HANA 2022+, '
                'providing strong compile-time typing, standardized error reporting, and clean '
                'LUW integration without needing Standard ABAP wrappers.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A team completing the RAP630 workshop wants to design their own custom IS-Oil '
                'Hydrocarbon Movement RAP Business Object in S/4HANA Cloud Private Edition so '
                'that future regional business units (or key users) can add fields and '
                'validations without modifying the core custom package. What architectural '
                'practices from RAP630 should they build into their custom RAP BO upfront?'
            ),
            "options": {
                "A": (
                    'Implement the BO as unmanaged without draft tables and lock its software '
                    'component against any external CDS or behavior extensions.'
                ),
                "B": (
                    'Expose the underlying custom Z-table directly through transaction `SE16N` '
                    'so regional business teams can alter columns via ad-hoc SQL DDL.'
                ),
                "C": (
                    'Build the hydrocarbon movement logic in classic `SE80` function groups '
                    'instead of RAP, because custom RAP Business Objects cannot be extensible.'
                ),
                "D": (
                    'Add DDIC extension include structures, mark CDS views and BDEF '
                    '`extensible`, define stable aliases, and release the BO under contract C0 '
                    '(Extend).'
                ),
            },
            "correct": 'D',
            "explanation": (
                'RAP630 shows not only how to consume extensions but how to make a RAP BO '
                'extensible by design: adding extension include structures, marking CDS/BDEF '
                'artifacts `extensible`, exposing stable aliases, and assigning the C0 release '
                'contract.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'While studying the `SAP-samples/abap-platform-rap-workshops` index, a lead '
                'engineer plans a progressive 4-week upskilling track for senior ECC ABAPers '
                'transitioning to an S/4HANA Cloud Private Edition 2023 + BTP program. Which '
                'workshop sequence builds skills in the most logical pedagogical order?'
            ),
            "options": {
                "A": (
                    'Start directly with RAP640 wrapper coding on Day 1, skip core RAP100 '
                    'concepts entirely, and finish by building classic `SEGW` OData V2 '
                    'services.'
                ),
                "B": (
                    'Begin with RAP620 side-by-side Kubernetes integration, continue with '
                    'classic `SPDD`/`SPAU` adjustments, and conclude with introductory RAP100.'
                ),
                "C": (
                    'Start with RAP100 (core RAP), advance to RAP610 (on-stack) and RAP630 '
                    '(RAP extensibility), then tackle RAP640 (Private Edition wrappers) and '
                    'RAP620 (BTP).'
                ),
                "D": (
                    'Run only RAP630 across all four weeks because extending an existing BO '
                    'covers all Cloud Connector, Private Edition wrapper, and Steampunk '
                    'fundamentals.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Mastering core RAP mechanics first (RAP100) gives engineers the foundation '
                'needed for on-stack S/4HANA extensions (RAP610) and RAP BO extensibility '
                '(RAP630), before handling Private Edition Level B API mitigation (RAP640) and '
                'decoupled side-by-side BTP extensions (RAP620).'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An S/4HANA Cloud Private Edition developer completes the RAP640 workshop and '
                'proposes applying the wrapper pattern across an upcoming project. When the '
                "architect reviews the team's first five pull requests, they notice the "
                'developers wrapped three BAPIs even though released `I_*` RAP BOs already '
                'existed in the Private Edition Cloudification Repository '
                '(`objectReleaseInfo_PCELatest`). What governance rule from RAP640 did the '
                'developers violate?'
            ),
            "options": {
                "A": (
                    'RAP640 wrappers are strictly a fallback for genuine API gaps; teams must '
                    'check `objectReleaseInfo_PCELatest` first and use released Level A APIs '
                    'when available.'
                ),
                "B": (
                    'RAP640 wrappers are mandatory even when released Level A RAP BOs exist '
                    'because classic BAPIs always provide higher upgrade stability than RAP '
                    'BOs.'
                ),
                "C": (
                    'Developers should consult only the Public Cloud Cloudification Repository '
                    'view and disregard `objectReleaseInfo_PCELatest` on Private Edition '
                    'systems.'
                ),
                "D": (
                    'Custom C1 wrappers in Private Edition may only be created by SAP Support '
                    'via a customer incident rather than by partner ABAP engineers.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'The RAP640 wrapper pattern is an explicit clean-core mitigation for genuine '
                "gaps where no C1-released API exists on the customer's Private Edition "
                'release. Developers must always check `objectReleaseInfo_PCELatest` first and '
                'prioritize Level A released APIs before introducing any Level B wrapper.'
            ),
        },
    ],
    "3.1": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An enterprise customer signs a RISE with SAP and BTP Enterprise Agreement '
                '(BTPEA / CPEA) contract and wants to structure its SAP BTP landscape for '
                'Development, QA, and Production workloads across multiple business units. In '
                'the SAP BTP account model, what does the Global Account directly represent?'
            ),
            "options": {
                "A": (
                    'A single Kubernetes worker cluster provisioned inside one hyperscaler '
                    'availability zone for running containerized BTP workloads.'
                ),
                "B": (
                    'A runtime space inside a Cloud Foundry Organization where developers push '
                    'applications, bind backing services, and inspect container logs.'
                ),
                "C": (
                    "The top-level commercial container mapping to the customer's SAP "
                    'contract, holding purchased entitlements and quotas distributed to '
                    'directories/subaccounts.'
                ),
                "D": (
                    "An individual user's single sign-on identity profile and MFA factor "
                    'record stored inside SAP Cloud Identity Services (IAS).'
                ),
            },
            "correct": 'C',
            "explanation": (
                'The Global Account is the root of the SAP BTP account hierarchy and '
                "represents the customer's commercial contract with SAP (CPEA, BTPEA, PAYG, or "
                'Subscription). All purchased service entitlements and quotas originate at the '
                'global account level and are distributed downward.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A Basis/BTP architect is designing a clean DEV/QAS/PRD BTP landscape for an '
                'oil and gas enterprise operating in the Middle East. Why must Development, '
                'QA, and Production applications be isolated into separate BTP Subaccounts '
                'rather than placed inside a single shared subaccount?'
            ),
            "options": {
                "A": (
                    'Subaccounts isolate region, IAS trust, destinations, entitlements, and '
                    'Cloud Connector tunnels—preventing non-prod changes from impacting '
                    'Production.'
                ),
                "B": (
                    'A single SAP BTP subaccount is technically limited to hosting at most one '
                    'deployed application and one subscribed SaaS service at any time.'
                ),
                "C": (
                    'SAP Cloud Transport Management refuses to move `.mtar` archives unless '
                    'DEV, QAS, and PRD subaccounts belong to separate commercial SAP '
                    'contracts.'
                ),
                "D": (
                    'Cloud Foundry and Kyma entitlements are automatically revoked by BTP '
                    'Cockpit whenever more than five developers access the same subaccount.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Subaccounts isolate security boundaries, Identity Authentication trust, '
                'destinations, Cloud Connector tunnels, entitlements, and hyperscaler regions. '
                'Separating DEV, QAS, and PRD into dedicated subaccounts is a fundamental SAP '
                'BTP best practice.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A BTP administrator tries to create a new SAP HANA Cloud instance inside a '
                'newly created `ENOC-DEV-ME` subaccount, but the SAP HANA Cloud service does '
                "not appear in the subaccount's Service Marketplace. The global account "
                'contract includes SAP HANA Cloud. What step did the administrator forget?'
            ),
            "options": {
                "A": (
                    "Installing SAP Cloud Connector on the administrator's workstation and "
                    "mapping port 443 to unlock the subaccount's Service Marketplace catalog."
                ),
                "B": (
                    'Allocating the SAP HANA Cloud entitlement and service-plan quota from the '
                    'Global Account (or Directory) to `ENOC-DEV-ME` in Entity Assignments.'
                ),
                "C": (
                    'Opening a formal SAP Support ticket to provision a brand-new BTP Global '
                    'Account dedicated exclusively to SAP HANA Cloud instances.'
                ),
                "D": (
                    'Converting the `ENOC-DEV-ME` subaccount from the Multi-Cloud foundation '
                    'to the legacy SAP BTP Neo environment before browsing services.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Services purchased at the Global Account level are not visible in a '
                "subaccount's Service Marketplace until an administrator explicitly assigns "
                'the required service plans and quotas via Entity Assignments (Global Account '
                '-> optional Directory -> Subaccount).'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A conglomerate with four subsidiaries—Refining, Retail Fuel, Aviation, and '
                'Shared Corporate Services—shares a single SAP BTP Global Account. Each '
                'subsidiary wants delegated administrative control over its own Dev/QA/Prod '
                'subaccounts, cost reporting, and entitlement budgets without viewing or '
                "modifying other subsidiaries' subaccounts. Which BTP account-model construct "
                'provides this hierarchical governance?'
            ),
            "options": {
                "A": (
                    'Multiple Cloud Foundry Spaces nested inside one shared subaccount, '
                    'sharing one trust configuration and one flat entitlement pool across '
                    'subsidiaries.'
                ),
                "B": (
                    'Distinct SAP Cloud Connector Location IDs registered directly against the '
                    'Global Account to partition billing invoices per subsidiary.'
                ),
                "C": (
                    'Subaccount-level BTP Destinations tagged with custom subsidiary HTTP '
                    'headers to isolate developer permissions and cost budgets.'
                ),
                "D": (
                    'BTP Directories with Authorizations and Entitlements enabled, giving each '
                    'subsidiary delegated admin control, quota caps, and cost rollup.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'BTP Directories provide flexible hierarchical grouping (up to multiple '
                'levels) under a Global Account. Enabling directory features for '
                'Authorizations and Entitlements allows delegated administration, sub-budget '
                'entitlement control, and structured cost/usage reporting per business unit.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'When creating a new BTP Subaccount in the BTP Cockpit, the administrator must '
                'select a Provider and Region (for example, Microsoft Azure UAE North or AWS '
                'Europe Frankfurt) and enter a Subdomain. What important constraint applies to '
                'the chosen Region and Subdomain after subaccount creation?'
            ),
            "options": {
                "A": (
                    'Both the Region and Subdomain can be changed in place or migrated across '
                    'hyperscalers at any time via Subaccount Settings with zero downtime.'
                ),
                "B": (
                    'The Region controls only the BTP Cockpit display language and time zone, '
                    'without affecting where databases or application containers physically '
                    'run.'
                ),
                "C": (
                    'The Region (hyperscaler data center) and Subdomain are immutable after '
                    'creation—changing them requires rebuilding a new subaccount and '
                    'migrating.'
                ),
                "D": (
                    'All subaccounts within one Global Account are permanently locked to the '
                    'same hyperscaler region and cannot span multiple geographic regions.'
                ),
            },
            "correct": 'C',
            "explanation": (
                "A subaccount's region (hyperscaler data center) and subdomain (used in URLs "
                'and tenant routing) are fixed at creation time and cannot be changed in '
                'place. Meanwhile, a single Global Account can host subaccounts in different '
                'regions and hyperscalers to satisfy data-residency or latency needs.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An enterprise running SAP S/4HANA Cloud Private Edition on Microsoft Azure in '
                'the UAE region is choosing the BTP region for its Production side-by-side '
                'apps and Integration Suite subaccounts. Why is region proximity and '
                'service-availability verification critical before creating the subaccounts?'
            ),
            "options": {
                "A": (
                    'SAP BTP refuses to establish a Cloud Connector reverse tunnel unless the '
                    'subaccount and S/4HANA Private Edition share the exact same physical '
                    'host.'
                ),
                "B": (
                    'Proximity lowers latency and meets data-residency rules, while SAP '
                    'Discovery Center confirms every needed BTP service is available in that '
                    'data center.'
                ),
                "C": (
                    'Every SAP BTP service, runtime, and AI plan is guaranteed to launch '
                    'simultaneously with identical capabilities across all global regions.'
                ),
                "D": (
                    'Provisioning a subaccount outside Europe automatically downgrades a paid '
                    'BTPEA Global Account to Free Tier plans with no production SLA.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Not every BTP service is available in every hyperscaler data center. '
                'Architects must balance data residency and low latency to the S/4HANA Private '
                'Edition system against service availability verified in the SAP Discovery '
                'Center.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                "A BTP platform administrator is reviewing a customer's monthly CPEA/BTPEA "
                'cloud-credit burn report and discovers that a Sandbox subaccount unexpectedly '
                'consumed 40% of the monthly budget by spinning up large SAP HANA Cloud and '
                'ABAP environment instances. How should the administrator enforce hard '
                'guardrails using the BTP account model?'
            ),
            "options": {
                "A": (
                    'Place Sandbox subaccounts in a capped Sandbox Directory, restrict paid '
                    'plans via Entitlement quotas, favor `free` plans, and monitor Usage & '
                    'Cost alerts.'
                ),
                "B": (
                    'Assign Global Account Administrator privileges to every sandbox developer '
                    'so individuals can self-audit monthly cloud-credit statements in Cockpit.'
                ),
                "C": (
                    'Delete and recreate the entire Global Account on the last Friday of each '
                    'month to reset accumulated BTPEA/CPEA cloud-credit consumption.'
                ),
                "D": (
                    'Consolidate Production applications into the Sandbox subaccount so all '
                    'monthly cloud-credit charges roll up under a single subaccount line item.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'BTP Entitlements and Directory quota caps act as hard governance guardrails '
                'preventing non-production or sandbox users from provisioning oversized paid '
                'plans, complemented by Usage & Cost Management monitoring and budgets.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                "A BTP architect is deciding whether to structure the company's BTP "
                'Directories by Lifecycle Stage (DEV / QAS / PRD directories containing '
                'project subaccounts) versus by Business Unit / Domain (Finance, Logistics, '
                'Core Integration directories each containing Dev/QA/Prod subaccounts). What '
                'is the key architectural criterion that should drive this directory design?'
            ),
            "options": {
                "A": (
                    'SAP BTP enforces a single mandatory Stage-first directory layout and '
                    'rejects any Business-Unit or Domain-first hierarchy during creation.'
                ),
                "B": (
                    'Each BTP Directory is limited to holding at most two subaccounts, forcing '
                    'enterprises to create a separate directory for every application.'
                ),
                "C": (
                    'Directory naming directly determines which runtimes (Cloud Foundry, Kyma, '
                    'or ABAP) are permitted inside its child subaccounts.'
                ),
                "D": (
                    'Align the hierarchy with delegated administration, entitlement budgets, '
                    'and cost chargeback boundaries while keeping nesting simple and '
                    'maintainable.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'BTP supports flexible multi-level directory hierarchies. The optimal choice '
                "reflects the customer's operating model—specifically cost "
                'accounting/chargeback boundaries, delegated directory administration, and '
                'entitlement management—without introducing unnecessary nesting.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An organization runs SAP Integration Suite, SAP Build Work Zone, and three '
                'custom CAP applications on SAP BTP. A consultant proposes creating a single '
                'Production subaccount for Integration Suite, Work Zone, and all custom CAP '
                'apps versus dedicated subaccounts for Platform Services (Integration Suite / '
                'Work Zone) and Application Workloads. Why do many enterprise BTP blueprints '
                'separate central platform services (like Integration Suite or Cloud TMS) into '
                'dedicated subaccounts?'
            ),
            "options": {
                "A": (
                    'SAP Integration Suite cannot be subscribed to inside any BTP subaccount '
                    'where the Cloud Foundry runtime environment has also been enabled.'
                ),
                "B": (
                    'SAP doubles hourly BTPEA cloud-credit rates whenever more than two '
                    'platform services share the same Production BTP subaccount.'
                ),
                "C": (
                    'Isolating shared platform services (Integration Suite, cTMS, central Work '
                    'Zone) enforces least-privilege operator roles, audit boundaries, and '
                    'smaller blast radius.'
                ),
                "D": (
                    'Each BTP subaccount is restricted to maintaining a single outbound HTTP '
                    'Destination, preventing multiple services from coexisting.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Separating shared platform services (such as Cloud TMS, Integration Suite, or '
                'central Work Zone) from custom application subaccounts enforces '
                'least-privilege administration, isolates blast radius, and aligns neatly with '
                'enterprise operational teams (Integration vs App Dev vs Basis).'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A global enterprise establishes strict BTP naming conventions before rolling '
                'out 20 subaccounts across DEV, QAS, and PRD. A junior administrator names a '
                'new Production subaccount `my-test-sub1` with subdomain `my-test-sub1` and '
                'deploys SAP Build Work Zone and Integration Suite before realizing the naming '
                'mistake. What is the operational consequence?'
            ),
            "options": {
                "A": (
                    'While display name is editable, the subdomain is permanently embedded in '
                    'Work Zone URLs, OAuth issuers, and IAS trust—requiring a rebuild to fix.'
                ),
                "B": (
                    'Both display name and subdomain can be overwritten seamlessly via `btp '
                    'update accounts/subaccount --subdomain` with zero impact on running apps.'
                ),
                "C": (
                    'Subdomains are internal Cockpit labels never exposed in URLs, SAML '
                    'metadata, or OAuth tokens, so the typo carries zero technical impact.'
                ),
                "D": (
                    'SAP automated governance scripts rename any Production subaccount '
                    'containing `test` automatically during the next quarterly maintenance '
                    'window.'
                ),
            },
            "correct": 'A',
            "explanation": (
                "Although a subaccount's display name can be updated, its subdomain is "
                'permanently baked into application URLs, XSUAA/IAS OAuth endpoints, and SAML '
                'trust configurations. Defining clear naming standards (e.g., '
                '`<org>-<domain>-<stage>-<region>`) before provisioning prevents costly '
                'rebuilds.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise has both a Pay-As-You-Go (PAYG / BTPEA) Global Account for '
                'production BTP consumption and wants to automate repeatable subaccount '
                'provisioning (directories, subaccounts, entitlements, trust, role '
                'collections) for new business projects without manual Cockpit clicking. Which '
                'SAP-supported Infrastructure-as-Code / automation tools fit the BTP account '
                'model?'
            ),
            "options": {
                "A": (
                    'Classic S/4HANA `SM36` background batch jobs executing SAP GUI screen '
                    'recordings against the BTP Cockpit web interface.'
                ),
                "B": (
                    'Manual screenshot runbooks archived inside SAP Solution Manager and '
                    'replayed by Basis operators whenever a new project starts.'
                ),
                "C": (
                    "Modifying Cloud Connector's `scc_config.ini` file so the reverse proxy "
                    'provisions new BTP directories and allocates BTPEA entitlements.'
                ),
                "D": (
                    'The official Terraform Provider for SAP BTP (`SAP/btp`), the `btp` CLI, '
                    'and BTP Core Services APIs (CIS) for Git-versioned, repeatable '
                    'provisioning.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'SAP provides the official Terraform Provider for SAP BTP, the `btp` CLI, and '
                'Cloud Management / Core Services APIs so platform teams can codify '
                'directories, subaccounts, entitlement assignments, and trust configs '
                'consistently under Git version control.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                "A customer's SAP BTP architecture spans a Production Cloud Foundry subaccount "
                'and a Production Integration Suite subaccount, and management asks about '
                'multi-region disaster recovery (DR) in case an entire hyperscaler region goes '
                'offline. How does the BTP account model handle cross-region DR?'
            ),
            "options": {
                "A": (
                    'Every single BTP subaccount replicates all Cloud Foundry apps, HANA Cloud '
                    'databases, and Integration Suite iFlows globally across regions '
                    'automatically.'
                ),
                "B": (
                    'Because each subaccount is bound to one region, cross-region DR requires '
                    'paired secondary-region subaccounts plus data replication and failover '
                    'design.'
                ),
                "C": (
                    'Cross-region disaster recovery is technically impossible on SAP BTP '
                    'because a Global Account can only operate inside one hyperscaler region.'
                ),
                "D": (
                    'Enabling a BTP Directory automatically activates synchronous '
                    'active-active traffic failover across AWS, Microsoft Azure, and Google '
                    'Cloud.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Standard BTP services provide single-region High Availability across '
                'availability zones, but because a subaccount is bound to one region, true '
                'cross-region disaster recovery requires secondary-region subaccounts under '
                'the Global Account plus deliberate data replication, deployment automation, '
                'and traffic failover design.'
            ),
        },
    ],
    "3.2": [
        {
            "difficulty": 'Foundation',
            "question": (
                'A legacy SAP customer migrating old SAP Cloud Platform extensions asks the '
                'BTP architect whether they should deploy their new Fiori/CAP approval portal '
                'on the SAP BTP Neo environment because their older team members already know '
                'the Neo cockpit. What is the mandatory architectural guidance regarding Neo?'
            ),
            "options": {
                "A": (
                    "Neo is SAP's newest strategic runtime optimized for generative AI and CAP "
                    'Node.js workloads and should be prioritized over Cloud Foundry.'
                ),
                "B": (
                    'Neo is mandatory whenever SAP Cloud Connector links BTP subaccounts to '
                    'RISE with SAP S/4HANA Cloud Private Edition landscapes.'
                ),
                "C": (
                    'Neo and Kyma share the exact same managed Kubernetes engine, so deploying '
                    'to Neo automatically provisions autoscaling container pods.'
                ),
                "D": (
                    'Neo is legacy-only and on a sunset path; start zero new workloads on Neo '
                    'and target Multi-Cloud runtimes (Cloud Foundry, Kyma, or ABAP).'
                ),
            },
            "correct": 'D',
            "explanation": (
                'SAP BTP Neo is legacy-only and on a sunset path. All new side-by-side '
                "extensions, integrations, and applications must be built on SAP BTP's "
                'Multi-Cloud foundation using Cloud Foundry, Kyma, or the ABAP environment.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A development team is building a side-by-side SAP Cloud Application '
                'Programming Model (CAP) service in Node.js with a Fiori Elements HTML5 UI and '
                'wants a managed PaaS where they push Multi-Target Applications (`.mtar`) '
                'without managing Kubernetes clusters, Ingress controllers, or container '
                'orchestration YAML. Which SAP BTP runtime is the most natural default fit?'
            ),
            "options": {
                "A": (
                    'SAP BTP, ABAP environment, because it natively compiles Node.js CAP '
                    'services and hosts unmanaged Docker containers alongside ABAP CDS views.'
                ),
                "B": (
                    'SAP BTP, Cloud Foundry runtime, providing polyglot buildpacks (Node.js, '
                    'Java, Python), Orgs/Spaces, managed routing, and turnkey MTA/CAP deploys.'
                ),
                "C": (
                    'SAP BTP, Neo runtime, because Cloud Foundry supports only Java WAR files '
                    'and lacks HTML5 Fiori Elements repository integration.'
                ),
                "D": (
                    'Embedded Steampunk inside S/4HANA Private Edition, because side-by-side '
                    'CAP services must execute inside the core ERP ABAP kernel.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'SAP BTP Cloud Foundry is a developer-friendly polyglot PaaS supporting '
                'Node.js, Java, Python, and other buildpacks with turnkey MTA deployment, '
                'managed routing, and service bindings—making it the standard low-ops home for '
                'CAP and Fiori HTML5 extensions.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A cloud-native engineering team wants to deploy containerized polyglot '
                'microservices (Go, Python, and CAP Java), custom Docker images, event-driven '
                'serverless functions, and Helm charts with Istio service-mesh traffic '
                'management and fine-grained horizontal pod autoscaling on SAP BTP. Which '
                'runtime environment is built specifically for this Kubernetes-native '
                'workload?'
            ),
            "options": {
                "A": (
                    'SAP BTP, Cloud Foundry runtime, which exposes raw `kubectl` cluster '
                    'access to deploy custom Kubernetes Operators and Istio routing rules.'
                ),
                "B": (
                    'SAP BTP, ABAP environment, which natively orchestrates Helm charts, '
                    'custom Go binaries, and sidecar Docker containers inside ADT.'
                ),
                "C": (
                    'SAP BTP, Kyma runtime, offering a fully managed Kubernetes cluster with '
                    'Istio service mesh, serverless functions, API Gateway, and BTP Service '
                    'Operator.'
                ),
                "D": (
                    'SAP Build Process Automation, which provisions and autoscales managed '
                    'Kubernetes worker nodes for event-driven Python microservices.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'SAP BTP, Kyma runtime is a fully managed Kubernetes-based runtime on BTP '
                'offering container orchestration, Helm deployments, Istio service mesh, '
                'serverless functions, and native BTP Service Operator integration for '
                'consuming BTP backing services.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'How are logical boundaries and quotas organized inside an SAP BTP Cloud '
                'Foundry runtime enabled on a subaccount?'
            ),
            "options": {
                "A": (
                    'A subaccount maps 1:1 to a Cloud Foundry Org containing one or more '
                    'Spaces that isolate apps, service instances, roles, and memory/route '
                    'quotas.'
                ),
                "B": (
                    'A single Cloud Foundry Space spans across multiple Global Accounts and '
                    'hyperscaler data centers to pool unlimited memory automatically.'
                ),
                "C": (
                    'Cloud Foundry eliminates spaces entirely, placing all applications and '
                    'backing services into one shared namespace with no quota boundaries.'
                ),
                "D": (
                    'Cloud Foundry Orgs and Spaces are maintained inside S/4HANA transaction '
                    '`S_ATO_SETUP` and pushed downward into the BTP Cockpit.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Enabling Cloud Foundry in a BTP subaccount creates a Cloud Foundry Org mapped '
                'to that subaccount. Inside the Org, administrators create Spaces (with '
                'assigned memory and route quotas and Space Developer/Manager roles) to '
                'isolate workloads cleanly.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'An organization has a team of 15 experienced ABAP developers who need to '
                'build a decoupled side-by-side SaaS extension on SAP BTP without retraining '
                'on Node.js, Java, or Kubernetes administration. Which BTP runtime environment '
                'matches their skill set while keeping the solution cloud-native and '
                'upgrade-safe?'
            ),
            "options": {
                "A": (
                    'SAP BTP, Kyma runtime hosting a custom Linux Docker image compiled from '
                    'an on-premise ECC 6.0 NetWeaver application server kernel.'
                ),
                "B": (
                    'SAP BTP, Cloud Foundry runtime using a classic ABAP 7.40 buildpack that '
                    'exposes SAP GUI Dynpro screens over WebSockets.'
                ),
                "C": (
                    'SAP BTP, Neo runtime paired with the legacy HTML5 repository and classic '
                    'Java EE servlet containers for side-by-side extensions.'
                ),
                "D": (
                    "SAP BTP, ABAP environment ('Steampunk'), enabling ABAP engineers to build "
                    'cloud-native, upgrade-safe RAP extensions with ABAP Cloud and ADT.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'SAP BTP, ABAP environment enables existing ABAP engineers to deliver modern '
                'side-by-side RAP applications and multi-tenant extensions on BTP using ABAP '
                'Cloud and ADT without adopting an entirely new programming ecosystem.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A BTP architect is comparing how quotas and resource consumption work across '
                'Cloud Foundry, Kyma, and ABAP environment when estimating BTPEA cloud-credit '
                'costs for an energy client. Which statement accurately describes the primary '
                'metering units across the three runtimes?'
            ),
            "options": {
                "A": (
                    'All three BTP runtimes are metered exclusively by the count of named '
                    'business users authenticated into SAP Build Work Zone each month.'
                ),
                "B": (
                    'Cloud Foundry, Kyma, and ABAP environment draw from a single unified GB '
                    'memory entitlement pool per Global Account at identical hourly rates.'
                ),
                "C": (
                    'Cloud Foundry meters primarily on app memory (GB), Kyma on cluster '
                    'capacity units (nodes/vCPU/RAM/storage), and ABAP environment on ACUs and '
                    'HCUs.'
                ),
                "D": (
                    'Kyma and ABAP environment run free of charge under BTPEA once at least 4 '
                    'GB of Cloud Foundry memory has been entitled to a subaccount.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Each BTP runtime has distinct sizing and metering units: Cloud Foundry '
                'consumes application memory (GB), Kyma consumes cluster capacity units '
                '(nodes, vCPU, RAM, storage), and ABAP environment consumes ACUs and HCUs.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An architect is deploying three small CAP Node.js extensions (256 MB–512 MB '
                'each) for an S/4HANA Private Edition customer that has no dedicated '
                'Kubernetes platform-engineering team. A vendor suggests spinning up three '
                'separate production Kyma clusters instead of Cloud Foundry. Why is Cloud '
                'Foundry generally more cost-effective and lower-overhead for small-to-medium '
                'CAP workloads?'
            ),
            "options": {
                "A": (
                    'SAP BTP Kyma runtime cannot execute CAP Node.js microservices or '
                    'establish service bindings to SAP HANA Cloud databases.'
                ),
                "B": (
                    'Cloud Foundry scales down to small per-app memory footprints with minimal '
                    'ops, whereas each Kyma cluster carries baseline worker-node costs and K8s '
                    'ops.'
                ),
                "C": (
                    'Cloud Foundry includes native SAP GUI emulation for CAP Fiori apps, while '
                    'Kyma supports only headless command-line backend APIs.'
                ),
                "D": (
                    'SAP licensing prohibits provisioning more than one Kyma cluster across an '
                    'entire enterprise Global Account regardless of BTPEA credits.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Kyma excels for larger container/microservice estates, event-driven '
                'workloads, and teams with Kubernetes skills, but carries a minimum cluster '
                'worker-node cost baseline. Cloud Foundry offers lower entry cost and simpler '
                'operations for small-to-medium CAP and Fiori workloads.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A customer already runs SAP Integration Suite and a few CAP extensions in a '
                'BTP Cloud Foundry subaccount, and now wants to add an event-driven '
                'microservice written in Python that listens to SAP Event Mesh / Advanced '
                'Event Mesh events and requires custom OS libraries compiled into a Docker '
                'container. Can the same subaccount run both Cloud Foundry and Kyma, or how '
                'should this be handled?'
            ),
            "options": {
                "A": (
                    'Yes—subaccounts can run multiple runtimes, or Kyma can live in a '
                    'dedicated subaccount in the same Global Account binding BTP services via '
                    'Service Operator.'
                ),
                "B": (
                    'No—SAP enforces mutual exclusivity so a single Global Account cannot run '
                    'both Cloud Foundry and Kyma workloads under the same contract.'
                ),
                "C": (
                    'Custom Python containers can only execute inside SAP BTP ABAP environment '
                    'by embedding their OS libraries inside an ABAP CDS view entity.'
                ),
                "D": (
                    'Containerized Python microservices must be rewritten into classic ABAP '
                    'function modules and deployed inside S/4HANA Private Edition.'
                ),
            },
            "correct": 'A',
            "explanation": (
                "SAP BTP's Multi-Cloud architecture supports running Cloud Foundry, Kyma, and "
                'ABAP environments side by side within the same Global Account (and even the '
                'same subaccount if desired), letting teams pick the optimal runtime per '
                'workload while consuming shared BTP services.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A developer deploys a CAP application to Cloud Foundry that must bind to SAP '
                'HANA Cloud, the Destination Service, Connectivity Service, and XSUAA. How '
                'does the Cloud Foundry runtime inject service credentials and endpoints into '
                'the running application container?'
            ),
            "options": {
                "A": (
                    'By committing plaintext database passwords and OAuth client secrets into '
                    "the application's Git repository during `cf push`."
                ),
                "B": (
                    'By emailing generated service credentials to the Space Developer to enter '
                    'manually through an admin setup page after every container restart.'
                ),
                "C": (
                    'By storing all BTP backing-service credentials inside S/4HANA table '
                    '`TVARVC` and reading them over RFC when the Node.js process boots.'
                ),
                "D": (
                    'Through service bindings injected as `VCAP_SERVICES` environment '
                    'variables (or mounted secrets) managed by Cloud Foundry and `mta.yaml`.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'In Cloud Foundry, binding BTP service instances (defined in `mta.yaml` or `cf '
                'bind-service`) injects runtime connection details and credentials securely '
                'via `VCAP_SERVICES` without hardcoding secrets in source code.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise team deploys a high-throughput telemetry-ingestion workload on '
                'SAP BTP, Kyma runtime that must consume SAP HANA Cloud, XSUAA/IAS, and the '
                'BTP Destination Service. Instead of manually copying service keys into '
                'Kubernetes ConfigMaps, what is the native Kyma mechanism for provisioning and '
                'binding BTP backing services?'
            ),
            "options": {
                "A": (
                    "Execute `cf bind-service` inside the Kyma pod's entrypoint shell script "
                    'each time Kubernetes schedules a new container replica.'
                ),
                "B": (
                    'Store plain JSON BTP service keys inside a publicly readable '
                    "object-storage bucket downloaded by the pod's init container at startup."
                ),
                "C": (
                    'Use the SAP BTP Service Operator in Kyma with `ServiceInstance` and '
                    '`ServiceBinding` CRDs to provision services and mount Kubernetes Secrets.'
                ),
                "D": (
                    'Configure an outbound Communication Arrangement inside S/4HANA Private '
                    'Edition to push XSUAA credentials into Kyma namespaces.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'The SAP BTP Service Operator integrates Kyma natively with SAP BTP Service '
                'Manager: declarative `ServiceInstance` and `ServiceBinding` CRDs provision '
                'BTP services and inject credentials directly as Kubernetes Secrets into pods.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An architect notices that a production CAP Node.js service running on SAP BTP '
                'Cloud Foundry was deployed with `instances: 1` in its `mta.yaml` and stores '
                "uploaded fuel-delivery PDFs on the container's local `/tmp` filesystem. What "
                'two production resilience risks exist in this Cloud Foundry deployment?'
            ),
            "options": {
                "A": (
                    'Cloud Foundry applies a 10x penalty multiplier whenever `instances: 1` is '
                    'configured and blocks outbound HTTPS calls to S/4HANA destinations.'
                ),
                "B": (
                    'A single instance lacks zero-downtime HA across restarts, and ephemeral '
                    'container `/tmp` storage wipes PDFs on restage—use SAP Object Store or '
                    'DMS.'
                ),
                "C": (
                    'Cloud Foundry marks `/tmp` read-only at runtime and refuses to start any '
                    'Node.js CAP container unless `instances: 10` is declared in `mta.yaml`.'
                ),
                "D": (
                    'Writing PDFs into `/tmp` replicates every file automatically into SAP '
                    'HANA Cloud in-memory tables, quickly exhausting HANA storage quotas.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Cloud Foundry follows 12-factor cloud-native principles: application '
                'containers are stateless and ephemeral (local disk is wiped on restart or '
                'restage), and production services require at least 2 instances across '
                'availability zones for high availability and zero-downtime deployments.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise has a hybrid landscape: S/4HANA Cloud Private Edition 2023 '
                '(with on-stack embedded Steampunk), SAP BTP Cloud Foundry, SAP BTP Kyma, and '
                'SAP BTP ABAP environment. A new requirement asks for (1) a tightly coupled '
                'IS-Oil pricing extension, (2) a lightweight approval Fiori/CAP app for 300 '
                'employees, and (3) a GPU-adjacent Python/Docker microservice suite with '
                'custom Istio mTLS routing. Which runtime allocation is most sound?'
            ),
            "options": {
                "A": (
                    'Place (1) in on-stack ABAP Cloud (embedded Steampunk), (2) in BTP Cloud '
                    "Foundry (CAP + Fiori), and (3) in BTP Kyma—matching each workload's "
                    'profile.'
                ),
                "B": (
                    'Place all three workloads inside SAP BTP ABAP environment so the '
                    'enterprise operates a single unified runtime across ABAP, CAP, and '
                    'Python.'
                ),
                "C": (
                    'Place all three workloads inside classic Standard ABAP in S/4HANA Private '
                    'Edition to eliminate BTP consumption and Kubernetes networking.'
                ),
                "D": (
                    'Place (1) in BTP Kyma, (2) in legacy SAP BTP Neo, and (3) in S/4HANA '
                    'key-user Custom Business Objects for maximum platform decoupling.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Effective BTP and clean-core architecture matches each workload to its ideal '
                'runtime: tightly coupled ERP logic on-stack in ABAP Cloud, standard CAP/Fiori '
                'side-by-side apps in low-ops Cloud Foundry, and containerized/service-mesh '
                'microservices in Kubernetes-based Kyma.'
            ),
        },
    ],
    "3.3": [
        {
            "difficulty": 'Foundation',
            "question": (
                'During a client steering-committee presentation after SAP Sapphire (May '
                "2026), an executive asks how the newly announced 'SAP Business AI Platform' "
                "relates to the 'SAP BTP' slides presented during the original RFP. Which "
                'three SAP platform pillars were unified under the SAP Business AI Platform '
                'umbrella at Sapphire 2026?'
            ),
            "options": {
                "A": (
                    'SAP Business Technology Platform (SAP BTP), SAP Business Data Cloud '
                    '(BDC), and SAP Business AI.'
                ),
                "B": 'SAP ECC 6.0, SAP Process Orchestration (PI/PO), and SAP BTP Neo.',
                "C": 'SAP Concur, SAP Ariba, and SAP Fieldglass transactional ERP applications.',
                "D": 'SAP GUI for Windows, SAP Solution Manager 7.2, and SAP NetWeaver Portal.',
            },
            "correct": 'A',
            "explanation": (
                "At SAP Sapphire in May 2026 ('SAP unveils the autonomous enterprise'), SAP "
                "introduced 'SAP Business AI Platform' to unify SAP BTP, SAP Business Data "
                'Cloud (BDC), and SAP Business AI into a single cohesive platform narrative.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A Basis/BTP consultant preparing for the `C_ADBTP` certification searches SAP '
                "Learning for 'Administrating SAP BTP' and instead finds a learning journey "
                "titled 'Administrating SAP Business AI Platform' and a course titled "
                "'Operating SAP Business AI Platform'. Did the consultant find the wrong "
                'certification track?'
            ),
            "options": {
                "A": (
                    'Yes—`C_ADBTP` was permanently retired at Sapphire 2026 and no longer '
                    'examines BTP subaccounts, Cloud Connector, IAS/IPS, or platform security.'
                ),
                "B": (
                    "Yes—'Administrating SAP Business AI Platform' tests exclusively custom "
                    'Python LLM model training and omits all SAP BTP administration skills.'
                ),
                "C": (
                    'No—after Sapphire 2026, SAP renamed the learning journeys, courses, and '
                    "`C_ADBTP` titles to 'SAP Business AI Platform' while keeping core BTP "
                    'admin topics.'
                ),
                "D": (
                    'No—SAP merged `C_ADBTP` into `C_ABAPD`, so Basis administrators are now '
                    'tested exclusively on building managed RAP CDS views in Eclipse ADT.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'After Sapphire 2026, SAP updated course and certification titles—including '
                "`C_ADBTP` and 'Operating SAP Business AI Platform'—to reflect the new SAP "
                'Business AI Platform umbrella name while retaining core BTP administration '
                'topics.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                "While completing the 'Operating SAP Business AI Platform' course on "
                "learning.sap.com, a junior consultant notices that the course title says 'SAP "
                "Business AI Platform', yet most lesson bodies, diagrams, CLI commands "
                "(`btp`), and URLs still say 'SAP BTP'. What is the accurate explanation for "
                'this discrepancy?'
            ),
            "options": {
                "A": (
                    'The underlying lessons are obsolete content from 2018 that SAP forgot to '
                    'remove and should be skipped in favor of legacy Neo documentation.'
                ),
                "B": (
                    'SAP renamed top-level platform, course, and certification titles at '
                    'Sapphire 2026, while most technical lesson text, APIs, CLI (`btp`), and '
                    'URLs still say BTP.'
                ),
                "C": (
                    'SAP BTP and SAP Business AI Platform are unrelated products from '
                    'different divisions mistakenly merged inside the SAP Learning catalog.'
                ),
                "D": (
                    'The `btp` CLI has been retired and replaced by a mandatory Joule voice '
                    'assistant for all subaccount, entitlement, and trust administration.'
                ),
            },
            "correct": 'B',
            "explanation": (
                "As noted in SAP's post-Sapphire 2026 transition, top-level marketing, course, "
                "and certification titles adopted 'SAP Business AI Platform', whereas most "
                'technical lesson content, URLs, cockpit labels, and CLI commands still use '
                "'SAP BTP'."
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                "A client's procurement officer reviews an SAP BTP architecture blueprint "
                'prepared by the consulting team and asks whether the Sapphire 2026 naming '
                "change to 'SAP Business AI Platform' means their existing BTPEA/CPEA "
                'subaccounts, Cloud Foundry apps, and Integration Suite tenants must be '
                'migrated to a brand-new hyperscaler platform. How should the architect '
                'respond?'
            ),
            "options": {
                "A": (
                    'Yes—all existing SAP BTP subaccounts must be decommissioned and rebuilt '
                    'on a brand-new proprietary SAP hyperscaler before the end of 2026.'
                ),
                "B": (
                    'Yes—Cloud Foundry, Kyma, and Cloud Connector are removed under SAP '
                    'Business AI Platform and replaced entirely by Joule Studio agents.'
                ),
                "C": (
                    'Yes—existing S/4HANA Private Edition customers lose access to Integration '
                    'Suite and Work Zone unless they first purchase SAP Business Data Cloud.'
                ),
                "D": (
                    'No—it is a strategic umbrella unifying BTP, Business Data Cloud, and '
                    'Business AI; existing BTP subaccounts, runtimes, and BTPEA contracts keep '
                    'running.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'The Sapphire 2026 introduction of SAP Business AI Platform unifies BTP, '
                'Business Data Cloud, and Business AI under one platform vision—it does not '
                'invalidate or force migration of existing BTP subaccounts, runtimes, or '
                'integrations.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'An enablement lead is updating internal onboarding links for new consultants '
                "and notices that the beginner course previously known as 'Exploring SAP BTP' "
                'now appears on SAP Learning under a new title. What is the updated title '
                'reflecting the broader platform positioning?'
            ),
            "options": {
                "A": "'Exploring SAP Platform Capabilities' (formerly 'Exploring SAP BTP').",
                "B": "'Exploring Classic SAP NetWeaver ABAP 7.50'.",
                "C": "'Migrating Off SAP BTP to Standalone Spreadsheets'.",
                "D": "'SAP Build Apps Standalone Fundamentals'.",
            },
            "correct": 'A',
            "explanation": (
                "SAP renamed the beginner overview course from 'Exploring SAP BTP' to "
                "'Exploring SAP Platform Capabilities' as part of aligning its curriculum "
                'around the unified SAP Business AI Platform narrative.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                "During an architecture board meeting with an energy client's CIO and CISO, "
                "some stakeholders refer to 'SAP BTP', others refer to 'SAP Business Data "
                "Cloud', and the SAP account executive refers to 'SAP Business AI Platform'. "
                'How should the lead architect communicate clearly so technical teams and '
                'executives stay aligned?'
            ),
            "options": {
                "A": (
                    "Insist that executives stop using 'SAP Business AI Platform' during "
                    'steering committees because the Sapphire 2026 name is strictly internal '
                    'to SAP.'
                ),
                "B": (
                    "Remove every mention of 'SAP BTP' from technical Basis runbooks, even "
                    'when documenting BTP Cockpit screens, `btp` CLI commands, or Destination '
                    'Service.'
                ),
                "C": (
                    "Position the umbrella as 'SAP Business AI Platform' for executives, map "
                    'its BTP/BDC/Business AI pillars clearly, and keep exact technical names '
                    'in runbooks.'
                ),
                "D": (
                    'Treat SAP Business Data Cloud, SAP BTP, and SAP Cloud Connector as '
                    'synonyms so executive and engineering teams use a single undifferentiated '
                    'term.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Clear communication bridges both worlds: positioning the unified platform '
                "vision ('SAP Business AI Platform') for executives while naming the exact "
                'underlying technical services (SAP BTP, BDC, SAP AI Core, Cloud Connector) in '
                'architecture blueprints and runbooks avoids ambiguity.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A consultant searching for documentation on BTP account models, Cloud '
                "Connector, and principal propagation types only 'SAP Business AI Platform "
                "Cloud Connector' into web search engines and gets far fewer technical results "
                'than expected. Why does this happen in 2026?'
            ),
            "options": {
                "A": (
                    'SAP Cloud Connector was discontinued at Sapphire 2026 and all of its Help '
                    'Portal documentation and SAP Notes were removed permanently.'
                ),
                "B": (
                    'SAP Help Portal configures `robots.txt` to prevent search engines from '
                    "indexing any technical page containing the phrase 'Business AI Platform'."
                ),
                "C": (
                    'Cloud Connector now supports only SAP Business Data Cloud pipelines and '
                    'no longer integrates with S/4HANA Private Edition landscapes.'
                ),
                "D": (
                    'Deep technical docs, SAP Notes, KBAs, GitHub samples, and Help Portal '
                    "URLs still predominantly use 'SAP BTP', so effective searches use both "
                    'terms.'
                ),
            },
            "correct": 'D',
            "explanation": (
                "While marketing pages, courses, and certification titles adopted 'SAP "
                "Business AI Platform', the vast majority of SAP Help Portal docs, SAP Notes, "
                "community blogs, and URLs still use 'SAP BTP', so effective research uses "
                'both terms.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                "At Sapphire 2026, SAP framed 'SAP Business AI Platform' around enabling the "
                "'autonomous enterprise' alongside Joule Studio and Joule Work. Why did SAP "
                'strategically unite SAP BTP, SAP Business Data Cloud, and SAP Business AI '
                'under one platform architecture?'
            ),
            "options": {
                "A": (
                    'To eliminate clean-core released APIs so autonomous AI agents can execute '
                    'direct SQL updates against modified SAP ERP tables.'
                ),
                "B": (
                    'Because autonomous enterprise AI relies on harmonized data (BDC), '
                    'governed models/agents (Business AI), and secure '
                    'integration/extensions/IAM (SAP BTP).'
                ),
                "C": (
                    'Because SAP discontinued SAP HANA Cloud and replaced it with unindexed '
                    'third-party file shares for generative AI grounding.'
                ),
                "D": (
                    'To require every RISE with SAP Private Edition customer to relocate their '
                    'S/4HANA ABAP stack inside SAP BTP Kyma containers.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Reliable enterprise AI cannot operate in a vacuum: it depends on harmonized '
                'business data (SAP Business Data Cloud), trusted AI orchestration/agents (SAP '
                'Business AI), and secure connectivity, identity, and extensions (SAP BTP)—all '
                'resting on clean-core APIs.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A Basis lead is preparing a team study plan for the `C_ADBTP` certification '
                "under its updated Sapphire 2026 positioning ('Administrating SAP Business AI "
                "Platform'). Which core technical domains remain essential exam competencies "
                'for `C_ADBTP`?'
            ),
            "options": {
                "A": (
                    'Account model & entitlements, runtimes (CF/Kyma/ABAP), Cloud Connector, '
                    'destinations, principal propagation, IAS/IPS, cTMS, and BTP security.'
                ),
                "B": (
                    'Classic ECC `RZ10` kernel tuning, Oracle tablespace reorganization, and '
                    'SAP NetWeaver PI/PO dual-stack Java administration.'
                ),
                "C": (
                    'Developing classic ABAP Dynpro screens, SAPscript print forms, and legacy '
                    'BDC batch-input session recordings in `SE38`.'
                ),
                "D": (
                    'Data-center rack cabling, bare-metal Linux kernel compilation, and '
                    'physical SAN fiber-channel storage multipathing.'
                ),
            },
            "correct": 'A',
            "explanation": (
                "Despite the updated 'SAP Business AI Platform' title, `C_ADBTP` remains the "
                'core BTP platform administration certification testing account structure, '
                'runtimes, connectivity (Cloud Connector/destinations/principal propagation), '
                'IAS/IPS, cTMS, operations, and BTP security.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise architect is mapping how SAP Business Data Cloud (now part of '
                'SAP Business AI Platform since Sapphire 2026) sits alongside SAP S/4HANA '
                'Cloud Private Edition and SAP BTP in a multi-year roadmap for an oil and gas '
                'enterprise. Which architectural placement is accurate?'
            ),
            "options": {
                "A": (
                    'SAP Business Data Cloud replaces S/4HANA Cloud Private Edition as the '
                    'primary transactional ERP system for refinery inventory and billing.'
                ),
                "B": (
                    'SAP Business Data Cloud replaces SAP Cloud Connector and terminates all '
                    'reverse-invoke RFC and HTTPS tunnels between BTP and S/4HANA.'
                ),
                "C": (
                    'SAP Business Data Cloud is solely an ABAP static-code scanner that '
                    'replaces ATC Clean Core checks and the Cloudification Repository.'
                ),
                "D": (
                    'SAP Business Data Cloud unifies Datasphere, SAP Analytics Cloud, managed '
                    'data products, and SAP Databricks as the analytical layer within the '
                    'platform.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Within SAP Business AI Platform, SAP Business Data Cloud brings together '
                'Datasphere, SAP Analytics Cloud, curated data products, and SAP Databricks '
                'for enterprise analytics and AI grounding—complementing rather than replacing '
                'S/4HANA transactional processing or BTP integration/extension services.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A consulting firm is drafting a 2026 Clean Core & BTP Target Operating Model '
                'for a regulated energy client. A reviewer points out that the document mixes '
                "'SAP Cloud Platform (SCP)', 'SAP BTP', and 'SAP Business AI Platform' "
                'inconsistently across chapters. What terminology standard should the '
                'architect enforce across all deliverables?'
            ),
            "options": {
                "A": (
                    "Standardize on 'SAP Cloud Platform (SCP)' throughout every chapter "
                    'because it is the oldest and most historically recognizable legacy name.'
                ),
                "B": (
                    "Replace every occurrence of 'SAP BTP' with 'SAP AI Core', including "
                    'sections covering Cloud Foundry spaces, Cloud Connector, and Cloud TMS.'
                ),
                "C": (
                    "Retire obsolete 'SCP' branding, introduce 'SAP Business AI Platform' as "
                    "the Sapphire 2026 umbrella, and keep 'SAP BTP' for technical platform "
                    'services.'
                ),
                "D": (
                    'Avoid naming any SAP platform layer in architecture documents and refer '
                    "to all cloud services generically as 'the external web server'."
                ),
            },
            "correct": 'C',
            "explanation": (
                "Retiring obsolete 'SAP Cloud Platform' branding, clearly explaining the "
                "Sapphire 2026 'SAP Business AI Platform' umbrella up front, and using "
                "accurate 'SAP BTP' terminology for technical services ensures executive "
                'currency and engineering precision.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                "A customer asks whether adopting SAP's Clean Core strategy on S/4HANA Cloud "
                'Private Edition becomes less important now that SAP Business AI Platform '
                '(Sapphire 2026) emphasizes autonomous AI agents and Joule Studio. How should '
                'the architect respond?'
            ),
            "options": {
                "A": (
                    'Clean core becomes optional because Joule agents automatically parse '
                    'modified SAP standard tables and implicit enhancements without released '
                    'APIs.'
                ),
                "B": (
                    'Clean core becomes even more vital—autonomous agents, Joule workflows, '
                    'and BDC data products depend on standardized processes, clean data, and '
                    'stable APIs.'
                ),
                "C": (
                    'Clean core applies exclusively to on-premise ECC 6.0 migrations and has '
                    'no architectural relationship with SAP Business AI Platform.'
                ),
                "D": (
                    'Customers must migrate all Clean Core Level A ABAP Cloud extensions out '
                    'of S/4HANA into SAP Databricks notebooks before enabling Joule.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Clean core is the prerequisite for the autonomous enterprise: standardized '
                'business processes, clean data models, and released APIs/events are exactly '
                'what allow Business Data Cloud data products and Joule AI agents on SAP '
                'Business AI Platform to act safely and accurately.'
            ),
        },
    ],
    "3.4": [
        {
            "difficulty": 'Foundation',
            "question": (
                "An oil and gas enterprise's CISO refuses to open any inbound ports on the "
                'corporate perimeter firewall to let SAP BTP cloud services reach its private '
                'S/4HANA Cloud Private Edition network. How does SAP Cloud Connector establish '
                'connectivity without requiring inbound corporate firewall rules?'
            ),
            "options": {
                "A": (
                    'It disables corporate perimeter inspection via UPnP and publishes S/4HANA '
                    'HTTPS and RFC ports directly onto public internet IP addresses.'
                ),
                "B": (
                    'It acts as a reverse-invoke proxy inside the private network initiating '
                    'an outbound mutual-TLS tunnel to BTP over port 443 for allow-listed '
                    'resources.'
                ),
                "C": (
                    'It copies the entire S/4HANA database snapshot onto encrypted removable '
                    'media synchronized nightly to the hyperscaler data center.'
                ),
                "D": (
                    'It requires every business user to run a desktop VPN client that proxies '
                    'BTP backend API calls through their personal workstation browser.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'SAP Cloud Connector uses a reverse-invoke architecture: it initiates an '
                'outbound TLS connection from the customer network to SAP BTP (typically over '
                'port 443), eliminating inbound firewall openings while providing fine-grained '
                'allow-list access control.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'While configuring Cloud-to-On-Premise mappings in SAP Cloud Connector for an '
                'S/4HANA Cloud Private Edition system (`s4h-prd-internal.corp.local:44300`), '
                'the administrator sets a Virtual Host of `s4h-prd.virtual:443`. What is the '
                'security and operational purpose of Virtual Host and Virtual Port mapping?'
            ),
            "options": {
                "A": (
                    'It hides real internal hostnames and ports from BTP '
                    'destinations—improving security and letting internal hosts change without '
                    'editing BTP destinations.'
                ),
                "B": (
                    'It registers a public DNS A-record on the internet so external suppliers '
                    'and mobile apps can resolve `s4h-prd.virtual` directly.'
                ),
                "C": (
                    'It automatically transforms legacy SOAP XML messages into OData V4 JSON '
                    'payloads without needing SAP Integration Suite.'
                ),
                "D": (
                    'It terminates and strips TLS encryption between Cloud Connector and '
                    'S/4HANA so ICM processes requests over cleartext HTTP.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Virtual Host/Port mapping decouples BTP destinations from real internal '
                'network topology: internal hostnames and ports are never exposed in the '
                'cloud, and migrating S/4HANA to a new internal host only requires updating '
                'the mapping inside Cloud Connector.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'An architect is reviewing which backend protocols SAP Cloud Connector '
                'natively supports when integrating BTP subaccounts with S/4HANA Cloud Private '
                'Edition and surrounding enterprise systems (such as corporate LDAP '
                'directories and legacy RFC interfaces). Which set of protocols does Cloud '
                'Connector support for Cloud-to-On-Premise access?'
            ),
            "options": {
                "A": (
                    'Only unencrypted HTTP on port 80 for basic REST lookups; HTTPS, RFC, and '
                    'enterprise directory protocols are unsupported.'
                ),
                "B": (
                    'Only classic SAP GUI DIAG traffic and direct HANA SQL ODBC database links '
                    'to on-premise database servers.'
                ),
                "C": (
                    'Only legacy FTP file transfers and SMTP mail relay streams between '
                    'on-premise mail servers and cloud tenants.'
                ),
                "D": (
                    'HTTP/HTTPS, RFC / RFC SNC, LDAP / LDAPS, and TCP / TCP SSL (plus Mail '
                    'where configured), each governed by explicit resource allow-lists.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'SAP Cloud Connector natively supports HTTP/HTTPS (OData/REST/SOAP), RFC and '
                'RFC SNC (for ABAP/Steampunk/Integration Suite RFC calls), LDAP/LDAPS (for '
                'identity directories), and TCP/TCP SSL, all governed by strict access-control '
                'rules.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A Basis administrator sets up an HTTPS mapping in SAP Cloud Connector to '
                'expose S/4HANA OData V4 services to SAP BTP. Out of convenience, the '
                "administrator configures the accessible resource path as `/` with 'Path and "
                "all sub-paths' enabled. Why will a security auditor immediately flag this "
                'configuration as a critical finding?'
            ),
            "options": {
                "A": (
                    'Cloud Connector rejects `/` with a configuration syntax error during save '
                    'and refuses to start the local Java Virtual Machine.'
                ),
                "B": (
                    'Allowing `/` automatically disables mutual TLS encryption across the '
                    'outbound tunnel between Cloud Connector and SAP BTP.'
                ),
                "C": (
                    'Exposing `/` with all sub-paths violates least privilege by opening every '
                    'S/4HANA ICF path (admin UIs, WebGUI) instead of specific API prefixes.'
                ),
                "D": (
                    'Allowing `/` automatically publishes every ABAP RFC function module in '
                    'S/4HANA as an unauthenticated public REST endpoint.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Cloud Connector enforces a deny-by-default allow-list model. Exposing `/` '
                'with all sub-paths defeats that protection by exposing every ICF path on '
                'S/4HANA; administrators must restrict access to exact required prefixes '
                '(e.g., `/sap/opu/odata/sap/API_SALES_ORDER_SRV` or specific RFC prefixes).'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'Production operations for an energy retailer cannot tolerate a single point '
                'of failure in SAP Cloud Connector, because all SAP Build Work Zone Fiori '
                'apps, CAP extensions, and Integration Suite iFlows depend on it to reach '
                'S/4HANA Cloud Private Edition. How does SAP Cloud Connector natively provide '
                'High Availability (HA)?'
            ),
            "options": {
                "A": (
                    'Install two independent standalone Cloud Connector VMs pointed at the '
                    'same subaccount with no pairing or configuration synchronization.'
                ),
                "B": (
                    'Deploy a paired Master and Shadow Cloud Connector on separate hosts; '
                    'config syncs continuously and the Shadow takes over automatically if '
                    'Master fails.'
                ),
                "C": (
                    'Launch two Cloud Connector OS daemons on the exact same virtual machine '
                    'bound to one network interface and shared storage disk.'
                ),
                "D": (
                    'Configure S/4HANA transaction `SM59` to launch an embedded backup Cloud '
                    'Connector inside SAP HANA memory during any network outage.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'SAP Cloud Connector supports native Master-Shadow High Availability: the '
                'Shadow instance continuously replicates configuration from the Master and '
                'automatically assumes control of the BTP tunnel upon Master failure—without '
                'manual intervention.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An enterprise has two isolated network zones—its RISE S/4HANA Private Edition '
                'network (hosted in Azure UAE) and a separate on-premise Refinery DMZ hosting '
                'legacy SCADA/terminal systems—and both must connect to the same Production '
                'BTP subaccount via separate Cloud Connector installations. How does SAP BTP '
                'route a Destination to the right Cloud Connector?'
            ),
            "options": {
                "A": (
                    'SAP BTP randomly round-robins outbound requests across both Cloud '
                    'Connectors until one tunnel responds with an HTTP 200 status.'
                ),
                "B": (
                    'SAP BTP strictly prohibits attaching more than one Cloud Connector '
                    'instance to the same subaccount under any network topology.'
                ),
                "C": (
                    'Each separate network zone requires purchasing a separate BTP Global '
                    'Account contract so tunnels never share a subaccount.'
                ),
                "D": (
                    'Assign a distinct `Location ID` (`RISE_UAE` vs `REFINERY_DMZ`) per Cloud '
                    'Connector connection and match it via `CloudConnectorLocationId` on '
                    'Destinations.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'When multiple Cloud Connector instances connect to the same BTP subaccount, '
                'each must be configured with a distinct Location ID. BTP Destinations then '
                'set `CloudConnectorLocationId` to direct traffic deterministically through '
                'the exact target tunnel.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A Basis consultant is configuring Cloud Connector for both non-production '
                '(DEV/QAS) and Production (PRD) BTP subaccounts. The infrastructure team asks '
                'whether one single Cloud Connector instance should serve DEV, QAS, and PRD '
                "simultaneously to save a virtual machine. What is SAP's recommended topology?"
            ),
            "options": {
                "A": (
                    'Isolate a dedicated Master/Shadow HA Cloud Connector pair strictly for '
                    'PRD from a separate DEV/QAS instance so non-prod changes never disrupt '
                    'PRD.'
                ),
                "B": (
                    'Attach DEV, QAS, Sandbox, and PRD subaccounts to one single Cloud '
                    'Connector VM because SAP charges a separate license fee per installed VM.'
                ),
                "C": (
                    'Install Cloud Connector directly onto the Production S/4HANA HANA '
                    'database host to eliminate internal network hops between ERP and DMZ.'
                ),
                "D": (
                    'Use Cloud Connector exclusively for DEV/QAS testing and expose Production '
                    'S/4HANA OData services directly onto the public internet.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'SAP Cloud Connector carries no per-instance license fee, and isolating a '
                'dedicated Master/Shadow HA pair for Production from non-production DEV/QAS '
                'instances prevents non-prod maintenance, upgrades, or admin errors from '
                'impacting Production traffic.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An on-premise S/4HANA Cloud Private Edition system needs to invoke a service '
                'hosted on SAP BTP (such as an SAP HANA Cloud database or a BTP Cloud Foundry '
                'service exposed via TCP/RFC) without opening broad direct internet access '
                'from the ERP host. Which SAP Cloud Connector feature enables secure '
                'On-Premise-to-Cloud connectivity?'
            ),
            "options": {
                "A": (
                    'Cloud-to-On-Premise Access Control virtual host mapping, which exposes '
                    'internal ERP HTTP paths to BTP Destination consumers.'
                ),
                "B": (
                    'Principal Propagation `CERTRULE` certificate minting, which issues '
                    'short-lived X.509 user certificates for inbound S/4HANA logons.'
                ),
                "C": (
                    'Cloud Connector Service Channels, opening controlled local ports on Cloud '
                    'Connector that tunnel on-premise traffic securely up to targeted BTP '
                    'services.'
                ),
                "D": (
                    'Disabling the Cloud Connector Admin UI TLS certificate so internal ERP '
                    'servers can push unencrypted packets through port 8443.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'While Cloud-to-On-Premise mappings expose internal backends to BTP, Cloud '
                'Connector Service Channels work in the opposite direction '
                '(On-Premise-to-Cloud), opening controlled local ports on Cloud Connector that '
                'tunnel traffic into specific BTP services.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An organization operates a Master/Shadow HA pair of SAP Cloud Connector '
                'instances. During a routine maintenance patch, the Basis team upgrades the '
                'Shadow instance to a newer major version first, leaving the Master on an '
                'older version for three weeks. What operational issue can this cause in an HA '
                'setup?'
            ),
            "options": {
                "A": (
                    'The Shadow instance automatically pushes its newer binaries to the Master '
                    'over SSH and upgrades the Master with zero restart.'
                ),
                "B": (
                    'Master and Shadow must run matching versions (upgraded together in the '
                    'same window) because version skew can break config sync and HA failover.'
                ),
                "C": (
                    'Running a newer Shadow alongside an older Master doubles available tunnel '
                    'bandwidth by enabling dual-version active-active routing.'
                ),
                "D": (
                    'The Master instance permanently deletes all BTP subaccount connections '
                    'whenever a paired Shadow instance is patched first.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'In a Cloud Connector Master/Shadow HA pair, SAP requires both instances to '
                'run the same version; during upgrades, teams update Shadow and Master in the '
                'same maintenance window to preserve configuration sync and reliable failover.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'During a security hardening review of SAP Cloud Connector in a critical '
                'infrastructure (oil & gas) environment, the auditor notes that the Cloud '
                'Connector Admin UI still uses the default self-signed certificate and the '
                'default `Administrator` built-in file-based account, with audit logging left '
                'at minimal level. What hardening package should Basis apply immediately?'
            ),
            "options": {
                "A": (
                    'Use corporate CA-signed certs, integrate UI auth with LDAP/IdP, set Audit '
                    'Log to `All` (SIEM-forwarded), and restrict port 8443 to admin subnets.'
                ),
                "B": (
                    'Publish port 8443 directly to the public internet with default '
                    'credentials so remote SAP Support engineers can inspect Cloud Connector '
                    'logs.'
                ),
                "C": (
                    'Downgrade all internal S/4HANA mappings from HTTPS to plain HTTP so Cloud '
                    'Connector no longer validates backend TLS certificates.'
                ),
                "D": (
                    'Disable Cloud Connector audit logging completely to reclaim 50 MB of '
                    'local disk space and reduce CPU overhead on the VM.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Hardening Cloud Connector for enterprise/critical-infrastructure production '
                'requires CA-signed UI/System certificates, externalized/least-privilege admin '
                'authentication, network-restricted port 8443 access, backend HTTPS trust '
                'validation, and full audit logging integrated with SIEM.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A BTP Integration Suite iFlow fails intermittently with `503 Service '
                'Unavailable` / `No tunnel found` when calling an S/4HANA Private Edition '
                'OData endpoint through Cloud Connector. Basis checks the Cloud Connector '
                'monitor and sees the subaccount status toggling between Connected and '
                'Disconnected every 45 seconds. What is the most likely infrastructure cause '
                'to investigate first?'
            ),
            "options": {
                "A": (
                    'An ABAP syntax error inside an unrelated key-user Custom Business Object '
                    'published in the S/4HANA DEV system earlier that day.'
                ),
                "B": (
                    'Insufficient SAP HANA Cloud disk quota allocated inside the BTP '
                    'subaccount causing Destination Service timeouts.'
                ),
                "C": (
                    'An expired dialog password inside S/4HANA transaction `SU01` for a single '
                    'inactive retail-operations business user.'
                ),
                "D": (
                    'Corporate outbound proxy SSL/TLS deep-packet inspection (re-signing mTLS '
                    'traffic) or aggressive idle-TCP timeouts dropping the persistent tunnel.'
                ),
            },
            "correct": 'D',
            "explanation": (
                "Cloud Connector's reverse tunnel relies on mutual TLS (client certificate "
                'authentication) to SAP BTP. Corporate proxies performing SSL/TLS inspection '
                '(re-signing traffic) or terminating persistent tunnels break the mTLS '
                'handshake; the BTP connectivity host must be bypassed from TLS inspection.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A Basis administrator is exposing a set of RFC function modules from S/4HANA '
                "Cloud Private Edition to SAP BTP, ABAP environment ('Steampunk') for remote "
                'ATC checks and a side-by-side app. Instead of allowing prefix `*` on the '
                'Cloud Connector RFC mapping, what best-practice access-control configuration '
                'should be applied?'
            ),
            "options": {
                "A": (
                    'Allow wildcard prefix `*` on the RFC mapping because remote RFC function '
                    'modules are strictly read-only and cannot alter S/4HANA data.'
                ),
                "B": (
                    'Switch all Steampunk RFC calls to plain HTTP GET endpoints because Cloud '
                    'Connector cannot filter individual RFC function module names.'
                ),
                "C": (
                    'Allow-list only exact required RFC function module names or narrow '
                    'prefixes (e.g., `SABP_REMOTE_ATC_*`) and enable RFC SNC for last-mile '
                    'security.'
                ),
                "D": (
                    'Expose the entire S/4HANA message server port over raw TCP without '
                    'resource filtering so Steampunk discovers function modules dynamically.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Cloud Connector supports granular RFC function-module allow-listing (exact '
                'name or narrow prefix). Restricting mappings strictly to required function '
                'modules—rather than wildcard `*`—prevents lateral invocation of sensitive RFC '
                'modules from the cloud.'
            ),
        },
    ],
    "3.5": [
        {
            "difficulty": 'Foundation',
            "question": (
                'A CAP application deployed in SAP BTP Cloud Foundry needs to call an S/4HANA '
                'Cloud Private Edition OData API exposed via SAP Cloud Connector using virtual '
                'host `s4h-qas.virtual:443`. When defining the HTTP Destination in the BTP '
                'Cockpit, which `Proxy Type` must the administrator select?'
            ),
            "options": {
                "A": (
                    '`Internet`, because SAP BTP communicates with Cloud Connector across '
                    'public internet HTTPS routes regardless of virtual host mapping.'
                ),
                "B": (
                    '`PrivateLink`, which is the sole proxy type supported by BTP Destination '
                    'Service when connecting to S/4HANA Cloud Private Edition.'
                ),
                "C": (
                    '`OnPremise`, instructing the BTP Connectivity Service to route outbound '
                    "calls through the subaccount's Cloud Connector tunnel to the virtual "
                    'host.'
                ),
                "D": (
                    '`Localhost`, which loops OData requests internally within the Cloud '
                    'Foundry space without traversing the Connectivity Service.'
                ),
            },
            "correct": 'C',
            "explanation": (
                "Setting `Proxy Type = OnPremise` tells SAP BTP's Connectivity and Destination "
                'services to route traffic through the Cloud Connector tunnel to the mapped '
                'virtual host. `Internet` is used for publicly reachable cloud or SaaS '
                'endpoints.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A BTP administrator configures a Destination to an S/4HANA Cloud Private '
                'Edition system that hosts multiple clients (`100` for customizing, `200` for '
                'sandbox, `300` for QA testing). Without specifying the target client, OData '
                'calls hit the default client `000` and fail authentication. How should the '
                'target S/4HANA client be specified on the BTP Destination?'
            ),
            "options": {
                "A": (
                    'Install three separate Cloud Connector virtual machines—one per S/4HANA '
                    'client number.'
                ),
                "B": (
                    'Modify S/4HANA profile parameter `login/system_client` to `300` before '
                    'every API call.'
                ),
                "C": 'Embed the client number inside the Cloud Connector Location ID string.',
                "D": (
                    'Add the Additional Property `sap-client = 300` on the BTP Destination (so '
                    'consumers and the SAP Cloud SDK automatically pass the target client).'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Setting the Additional Property `sap-client` on an S/4HANA HTTP Destination '
                'ensures that BTP consumers (Fiori launchpad/Work Zone, SAP Cloud SDK, CAP, '
                'App Router) target the intended S/4HANA client cleanly.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                "An administrator clicks the 'Check Connection' button on a newly created BTP "
                'Cockpit Destination pointing to an S/4HANA Private Edition OData service '
                '(`Proxy Type = OnPremise`) and receives `Connection to <dest> established. '
                'Response returned: 200 OK` (or `401`/`403` from backend). What does a '
                "successful network handshake from 'Check Connection' verify—and what does it "
                'not automatically guarantee?'
            ),
            "options": {
                "A": (
                    'It verifies tunnel, Location ID, virtual host, and TLS reachability, but '
                    'for `PrincipalPropagation` cannot validate end-user certs or PFCG roles.'
                ),
                "B": (
                    'It automatically executes sample OData POST and DELETE calls against '
                    'S/4HANA to confirm complete read/write functional permissions.'
                ),
                "C": (
                    'It performs only a local browser regex check on the URL syntax without '
                    'contacting Cloud Connector or the backend S/4HANA system.'
                ),
                "D": (
                    'It caches the backend OData metadata permanently in BTP so applications '
                    'keep functioning offline even if Cloud Connector disconnects.'
                ),
            },
            "correct": 'A',
            "explanation": (
                "'Check Connection' is a fast diagnostic confirming tunnel reachability, "
                'Location ID routing, virtual host mapping, and basic backend response, but '
                'user-scoped flows (like `PrincipalPropagation`) still require end-to-end user '
                'login testing to validate certificate mapping and PFCG roles.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                "A developer working in SAP BTP, ABAP environment ('Steampunk') needs to call "
                'an S/4HANA Private Edition RFC function module, while a CAP Node.js developer '
                'in Cloud Foundry needs to call an S/4HANA OData service. How does outbound '
                'connectivity configuration differ between Steampunk and Cloud Foundry?'
            ),
            "options": {
                "A": (
                    'Both Cloud Foundry and Steampunk rely exclusively on classic SAP GUI '
                    'transaction `SM59` to create and test RFC and HTTP destinations.'
                ),
                "B": (
                    'Cloud Foundry consumes BTP Destination Service entries from Cockpit, '
                    'whereas Steampunk uses Communication Systems/Arrangements bound to ADT '
                    'scenarios.'
                ),
                "C": (
                    'Cloud Foundry apps configure Fiori Communication Arrangements, whereas '
                    'Steampunk ABAP classes read `VCAP_SERVICES` JSON environment variables.'
                ),
                "D": (
                    'Neither runtime uses Cloud Connector; both establish direct outbound '
                    'socket connections to S/4HANA Private Edition over public IP addresses.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Cloud Foundry/Kyma apps consume BTP Destination Service definitions '
                'maintained in BTP Cockpit (via SAP Cloud SDK / App Router), whereas ABAP '
                'Cloud in Steampunk uses the Communication Management model (Communication '
                'Scenarios, Communication Systems, and Communication Arrangements) alongside '
                'Cloud Connector.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A Basis administrator is configuring SAP Build Work Zone, standard edition '
                'for Content Federation with an S/4HANA Cloud Private Edition system so '
                'on-premise Fiori tiles appear automatically in the central Work Zone site. '
                'Why does Work Zone Content Federation require two distinct destination '
                'patterns (a design-time technical destination and a runtime user-facing '
                'destination)?'
            ),
            "options": {
                "A": (
                    'BTP Cockpit restricts every Destination payload to 100 KB of JSON, '
                    'forcing Work Zone to split Fiori tile icons across two separate '
                    'destinations.'
                ),
                "B": (
                    'Work Zone cannot use HTTPS during design-time catalog synchronization and '
                    'must fall back to a secondary unencrypted FTP destination.'
                ),
                "C": (
                    'Design-time content exposure runs as a background technical pull, whereas '
                    'runtime app launch uses `PrincipalPropagation`/SSO for per-user '
                    'authorizations.'
                ),
                "D": (
                    'SAP Cloud Connector prohibits routing more than one HTTP endpoint path '
                    'through the same Location ID or virtual host mapping.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Work Zone Content Federation separates background metadata synchronization '
                '(design-time destination authenticated with a technical content-exposure '
                'user) from interactive runtime execution (runtime destination using Principal '
                'Propagation / SSO so end-user authorizations apply).'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An integration engineer is setting up SAP Cloud Transport Management (cTMS) '
                'to deploy Multi-Target Applications (`.mtar`) from a central cTMS subaccount '
                "into a target QA Cloud Foundry subaccount. Following SAP's cTMS tutorial, "
                "what artifacts are required to create the target Transport Node's "
                'Destination?'
            ),
            "options": {
                "A": (
                    'Generate target Deploy Service credentials/service key, create a BTP '
                    'Destination in the cTMS subaccount (`OAuth2ClientCredentials`/tech user), '
                    'and assign it to the node.'
                ),
                "B": (
                    'Configure an `OnPremise` RFC destination through SAP Cloud Connector '
                    "pointing directly to the QA developer's local workstation."
                ),
                "C": (
                    'Create an inbound Communication Arrangement inside S/4HANA Cloud Private '
                    'Edition referencing the GitHub repository URL.'
                ),
                "D": (
                    "Embed the Global Account Administrator's personal SSO credentials inside "
                    '`mta.yaml` so every transport node authenticates automatically.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Cloud TMS connects transport nodes to target runtimes (Cloud Foundry spaces, '
                'Integration Suite tenants, Work Zone, etc.) via BTP Destinations configured '
                'in the cTMS subaccount using target service keys (OAuth2 Client Credentials) '
                'or dedicated technical deployment credentials.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A BTP developer builds a CAP backend service that calls an external '
                'third-party fuel-pricing SaaS REST API secured by OAuth 2.0 '
                'machine-to-machine authentication (no end-user context involved). Which BTP '
                'Destination authentication type automatically handles OAuth token '
                'acquisition, caching, and refresh without writing custom token-fetch code?'
            ),
            "options": {
                "A": (
                    '`NoAuthentication`, passing the client secret as a URL query parameter '
                    'inside JavaScript code.'
                ),
                "B": (
                    '`PrincipalPropagation`, generating short-lived X.509 certificates for an '
                    'external SaaS API.'
                ),
                "C": (
                    '`BasicAuthentication`, typing the OAuth token service URL into the '
                    'Password field.'
                ),
                "D": (
                    '`OAuth2ClientCredentials`, configuring the Token Service URL, Client ID, '
                    'and Client Secret (or mTLS client certificate) directly on the BTP '
                    'Destination.'
                ),
            },
            "correct": 'D',
            "explanation": (
                '`OAuth2ClientCredentials` on a BTP Destination delegates OAuth 2.0 '
                'machine-to-machine token retrieval, caching, and renewal to the BTP '
                'Destination Service, keeping secrets out of application source code.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A BTP subaccount hosts two completely different CAP applications owned by two '
                'separate departments: Finance and Retail Operations. Finance wants its '
                'sensitive Treasury Bank API destination credentials to be inaccessible to the '
                'Retail Operations CAP app running in the same subaccount. How does the BTP '
                'Destination Service support this isolation?'
            ),
            "options": {
                "A": (
                    'BTP cannot isolate destinations inside one subaccount; every destination '
                    'is always globally readable by every deployed application.'
                ),
                "B": (
                    'Define the Treasury destination at the **service-instance level** on '
                    "Finance's dedicated Destination Service instance so only bound apps read "
                    'it.'
                ),
                "C": (
                    'Prefix the destination name with `Z_SECRET_` so Retail Operations CAP '
                    'apps cannot enumerate or look up the destination at runtime.'
                ),
                "D": (
                    'Move the Treasury Bank REST endpoint into SAP Cloud Connector virtual '
                    'host mappings instead of creating a BTP Destination.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'The BTP Destination Service supports both subaccount-level destinations '
                '(shared across the subaccount) and service-instance-level destinations '
                '(scoped strictly to apps bound to that specific Destination Service '
                'instance), providing least-privilege credential isolation.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A CAP application on BTP calls an SAP S/4HANA Cloud Public Edition (or '
                'external OAuth-protected SAP cloud API) over the Internet and must preserve '
                "the logged-in business user's identity without using Cloud Connector X.509 "
                'principal propagation. Which BTP Destination authentication flow exchanges '
                "the user's identity assertion for a user-scoped OAuth 2.0 access token on the "
                'target cloud system?'
            ),
            "options": {
                "A": (
                    '`BasicAuthentication` configured with a single shared technical '
                    'communication user and static password across all callers.'
                ),
                "B": (
                    '`OAuth2ClientCredentials`, which automatically embeds each logged-in '
                    "human user's S/4HANA PFCG roles inside a machine token."
                ),
                "C": (
                    '`OAuth2SAMLBearerAssertion` (or `OAuth2JWTBearer` / '
                    "`OAuth2UserTokenExchange`), exchanging the user's assertion for a "
                    'user-scoped target OAuth token.'
                ),
                "D": (
                    '`ClientCertificateAuthentication` paired with `Proxy Type = OnPremise` to '
                    'force public SaaS traffic through Cloud Connector.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'For cloud-to-cloud user propagation over the Internet (without Cloud '
                'Connector), BTP Destinations use OAuth 2.0 assertion-exchange flows such as '
                '`OAuth2SAMLBearerAssertion`, `OAuth2JWTBearer`, or `OAuth2UserTokenExchange` '
                "to propagate the authenticated user's context securely."
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise deploys a CAP + Fiori Elements MTA across DEV, QAS, and PRD BTP '
                'subaccounts via SAP Cloud Transport Management. The CAP app references a '
                'logical destination name `S4H_API` in its `package.json` / `cds.requires`. '
                'How should Destination configurations be managed across DEV, QAS, and PRD so '
                'the exact same `.mtar` archive promotes untouched across all stages?'
            ),
            "options": {
                "A": (
                    'Hardcode DEV, QAS, and PRD hostnames inside `srv/handler.js` with stage '
                    '`if/else` branches and rebuild a fresh `.mtar` before every promotion.'
                ),
                "B": (
                    'Embed Production S/4HANA endpoints and credentials inside `mta.yaml` so '
                    'DEV, QAS, and PRD test against the exact same live ERP data.'
                ),
                "C": (
                    'Have Basis engineers SSH into running Cloud Foundry containers to patch '
                    'target URLs inside JavaScript files after each cTMS import.'
                ),
                "D": (
                    'Keep the logical destination name (`S4H_API`) identical in all stages '
                    'while configuring stage-specific URLs, `sap-client`, and credentials per '
                    'subaccount.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Externalizing connectivity into identically named logical BTP Destinations '
                'per subaccount (DEV -> S4D, QAS -> S4Q, PRD -> S4P) allows a single immutable '
                '`.mtar` build artifact to promote cleanly across landscapes without code '
                'changes or credential leakage.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'In a multi-route Fiori/CAP application behind the SAP Managed Application '
                'Router (in SAP Build Work Zone), requests to `/s4h/sap/opu/odata/...` return '
                'HTTP 404 or fail to resolve the dynamic destination even though the '
                "destination `S4H_RUNTIME` exists in the subaccount and passes 'Check "
                "Connection'. Which Additional Property is commonly required on BTP "
                'Destinations consumed dynamically by HTML5 apps via the Managed App Router?'
            ),
            "options": {
                "A": (
                    '`sap-disable-csrf = true` to suppress CSRF token verification and bypass '
                    'Application Router route checks.'
                ),
                "B": (
                    '`HTML5.DynamicDestination = true` (paired with aligned `xs-app.json` '
                    'routes) so the Managed App Router exposes the destination to HTML5 apps.'
                ),
                "C": (
                    '`CloudConnectorLocationId = ALL` to broadcast API requests simultaneously '
                    'across every attached Cloud Connector tunnel.'
                ),
                "D": (
                    '`ProxyType = Neo` to activate legacy HTML5 reverse-proxy forwarding '
                    'inside a Multi-Cloud Cloud Foundry subaccount.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'The Managed Application Router requires destinations referenced dynamically '
                'by HTML5 apps to declare `HTML5.DynamicDestination = true` (and properly '
                'aligned `xs-app.json` routes) before forwarding browser API requests.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                "An ABAP Cloud team using SAP BTP, ABAP environment ('Steampunk') sets up an "
                'outbound RFC Communication Arrangement to S/4HANA Private Edition through '
                'Cloud Connector. They want outbound RFC calls to authenticate with mutual '
                'cryptographic trust rather than static basic username/password credentials. '
                'Which authentication configuration pair supports this cleanly?'
            ),
            "options": {
                "A": (
                    'Enable RFC SNC in Cloud Connector and S/4HANA (`STRUST` SNC PSE) and '
                    'select X.509 certificate or Principal Propagation on the Communication '
                    'Arrangement.'
                ),
                "B": (
                    "Pass plaintext user credentials inside the RFC function module's "
                    '`IMPORTING` parameters across unencrypted TCP port 3300.'
                ),
                "C": (
                    'Set S/4HANA profile parameter `auth/rfc_authority_check = 0` so Steampunk '
                    'RFC calls execute without backend authentication.'
                ),
                "D": (
                    'Wrap every RFC function module inside an unauthenticated public HTTP GET '
                    'SICF handler exposed directly to the internet.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Securing outbound RFC from Steampunk to S/4HANA Private Edition via Cloud '
                'Connector with RFC SNC and X.509 / Principal Propagation eliminates static '
                'passwords, encrypts the last-mile RFC leg, and enforces per-user or '
                'certificate-verified backend trust.'
            ),
        },
    ],
    "3.6": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An energy enterprise is rolling out SAP Build Work Zone and custom CAP apps '
                'on SAP BTP that query and post financial and logistics documents in SAP '
                'S/4HANA Cloud Private Edition. The internal audit team rejects using a single '
                'shared technical user (`BasicAuthentication`) on the BTP Destination. What '
                'business and security problem does Principal Propagation solve?'
            ),
            "options": {
                "A": (
                    'It eliminates SAP Cloud Connector completely by allowing employee '
                    'browsers to open direct HTTPS sessions to S/4HANA port 44300.'
                ),
                "B": (
                    'It assigns temporary `SAP_ALL` privileges to every authenticated BTP user '
                    'so backend authorization errors never interrupt Fiori apps.'
                ),
                "C": (
                    'It replaces all S/4HANA PFCG roles with browser-side JavaScript '
                    'permission checks stored inside SAP Build Work Zone tiles.'
                ),
                "D": (
                    "It propagates the authenticated business user's identity to S/4HANA so "
                    "each user's own PFCG authorizations and audit user ID apply."
                ),
            },
            "correct": 'D',
            "explanation": (
                "Principal Propagation passes the logged-in user's verified identity end to "
                'end from IAS/BTP through Cloud Connector to S/4HANA, ensuring per-user PFCG '
                'authorization enforcement, segregation of duties, and accurate individual '
                'audit trails (`CREATED_BY`, change documents, security audit log).'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'How does SAP Cloud Connector technically authenticate the propagated user to '
                'an SAP S/4HANA Cloud Private Edition HTTPS endpoint during Principal '
                'Propagation?'
            ),
            "options": {
                "A": (
                    "Cloud Connector decrypts the user's corporate Active Directory password "
                    'from the browser cookie and replays it via HTTP Basic Authentication.'
                ),
                "B": (
                    'Cloud Connector validates the user token from BTP, generates an '
                    "on-the-fly short-lived X.509 client certificate containing the user's "
                    'identity attributes signed by its System Certificate, and presents it to '
                    'S/4HANA ICM over TLS.'
                ),
                "C": (
                    'Cloud Connector creates a new `SU01` user account with a random password '
                    'for every HTTP request and deletes it afterward.'
                ),
                "D": (
                    "Cloud Connector sends the user's email address in an unsigned custom HTTP "
                    'header `X-Trust-Me-User` that S/4HANA accepts without verification.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'In HTTPS Principal Propagation, Cloud Connector verifies the BTP-issued user '
                'identity and dynamically mints a short-lived X.509 client certificate signed '
                'by its configured System Certificate (acting as an intermediate CA). S/4HANA '
                'validates the signature via `STRUST` and maps the certificate subject to the '
                'matching `SU01` user.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A Basis consultant is configuring S/4HANA Cloud Private Edition to accept '
                'short-lived X.509 user certificates forwarded by SAP Cloud Connector for '
                'HTTPS Principal Propagation. Which two S/4HANA ICM profile parameters must be '
                'set (in `RZ10`/instance profile) so ICM accepts client certificates forwarded '
                'by the trusted Cloud Connector proxy?'
            ),
            "options": {
                "A": (
                    '`login/no_automatic_user_sapstar = 1` and `rdisp/gui_auto_logout = 1800` '
                    'to control SAP GUI session timeouts.'
                ),
                "B": (
                    '`ssl/client_ciphersuites` and `icm/server_port_0` alone, because ICM '
                    'trusts any forwarded client certificate automatically once HTTPS runs.'
                ),
                "C": (
                    '`icm/HTTPS/trust_client_with_issuer` and '
                    "`icm/HTTPS/trust_client_with_subject` (matching Cloud Connector's System "
                    'Certificate) plus `icm/HTTPS/verify_client = 1`.'
                ),
                "D": (
                    '`auth/rfc_authority_check = 0` and `login/accept_sso2_ticket = 0` so ICM '
                    'skips signature verification for proxied HTTP headers.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Because Cloud Connector acts as a reverse proxy forwarding the short-lived '
                'X.509 user certificate inside an HTTP header over an mTLS connection, S/4HANA '
                "ICM must trust Cloud Connector's System Certificate via "
                '`icm/HTTPS/trust_client_with_issuer` and '
                '`icm/HTTPS/trust_client_with_subject` (plus `icm/HTTPS/verify_client = 1`).'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'After importing the Cloud Connector System Certificate (and its CA chain) '
                'into S/4HANA `STRUST` under SSL Server Standard, the Basis team needs S/4HANA '
                'to dynamically match incoming short-lived X.509 certificates (e.g., '
                '`CN=j.doe@enoc.example`) to the corresponding S/4HANA `SU01` user accounts '
                'without maintaining individual static `VUSREXTID` rows for 3,000 employees. '
                'Which S/4HANA transaction provides dynamic rule-based certificate mapping?'
            ),
            "options": {
                "A": (
                    'Transaction `CERTRULE` (Rule-Based Certificate Mapping), extracting `CN` '
                    'or `E` from trusted Cloud Connector certs to match `SU01` Email or Login '
                    'Name.'
                ),
                "B": (
                    'Transaction `S_ATO_SETUP`, which registers X.509 user certificates inside '
                    'Adaptation Transport Organizer workbench packages.'
                ),
                "C": (
                    'Transaction `ST05`, which intercepts incoming X.509 tokens and maps them '
                    'into SAP HANA SQL performance trace buffers.'
                ),
                "D": (
                    'Transaction `SE11`, by manually appending a custom X.509 certificate hash '
                    'column directly onto standard table `USR02`.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Transaction `CERTRULE` eliminates per-user certificate registration by '
                'defining explicit mapping rules (filtered by Issuer DN) that extract a '
                'subject attribute (such as Email or Login Name) from the Cloud Connector '
                'short-lived X.509 certificate and resolve the matching `SU01` user.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'In SAP Cloud Connector under Configuration -> On Premise -> Principal '
                'Propagation, the administrator defines the Subject Pattern for generated '
                'short-lived X.509 certificates as `CN=${email}, O=ENOC`. What must be true '
                'across SAP Cloud Identity Services (IAS), BTP, Cloud Connector, and S/4HANA '
                '`CERTRULE` for login to succeed?'
            ),
            "options": {
                "A": (
                    "Each user's S/4HANA `SU01` dialog password must be set identically to "
                    'their corporate email address stored in Microsoft Entra ID.'
                ),
                "B": (
                    "Cloud Connector's Subject Pattern is purely a display label for audit "
                    'logs and is ignored by S/4HANA `CERTRULE` during logon.'
                ),
                "C": (
                    'S/4HANA `CERTRULE` must match against `${name}` while Cloud Connector '
                    'emits `${email}`, because ICM translates between them automatically.'
                ),
                "D": (
                    "IAS must emit `email` to BTP, Cloud Connector's `${email}` pattern must "
                    'place it in `CN`, and `CERTRULE` must map `CN` to a unique `SU01` email.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Principal Propagation is an end-to-end attribute chain: the attribute emitted '
                'by IAS into BTP (`email`, `login_name`, or `user_id`) must match the variable '
                "in Cloud Connector's Subject Pattern and correspond uniquely to the target "
                '`SU01` field configured in S/4HANA `CERTRULE`.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'During initial configuration of Principal Propagation in Cloud Connector, a '
                'Basis administrator creates a self-signed System Certificate directly in '
                'Cloud Connector for a Production S/4HANA landscape, and also notices a '
                "separate 'CA Certificate' entry under On-Premise Principal Propagation. What "
                'is the exact architectural role of these two certificates in Cloud Connector?'
            ),
            "options": {
                "A": (
                    'Both certificates are optional cosmetic settings needed only when Cloud '
                    'Connector forwards unencrypted HTTP requests on port 80.'
                ),
                "B": (
                    'The **System Certificate** authenticates Cloud Connector to S/4HANA ICM '
                    '(`trust_client_with_*`), while the **CA Certificate** signs short-lived '
                    'user X.509 certs.'
                ),
                "C": (
                    'The System Certificate secures the Cloud Connector Admin UI on port 8443, '
                    'while the CA Certificate authenticates Cloud Connector to SAP BTP.'
                ),
                "D": (
                    "The CA Certificate is installed on each employee's browser while the "
                    'System Certificate is uploaded to SAP Business Accelerator Hub.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Cloud Connector uses two distinct certificates for Principal Propagation: the '
                'System Certificate authenticates the Cloud Connector proxy itself to S/4HANA '
                'ICM (`trust_client_with_*`), and the Principal Propagation CA Certificate '
                'signs the short-lived user X.509 certificates validated by S/4HANA '
                '`STRUST`/`CERTRULE`.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A Basis team completes HTTPS Principal Propagation setup between BTP, Cloud '
                'Connector, and S/4HANA Cloud Private Edition. When testing from SAP Build '
                'Work Zone, the browser returns HTTP 401 Unauthorized from S/4HANA. Checking '
                'ICM trace (`SMICM` level 2) reveals: `Peer certificate accepted, but '
                'forwarding client certificate rejected—issuer/subject not trusted`. What '
                'exact misconfiguration does this ICM trace pinpoint?'
            ),
            "options": {
                "A": (
                    'The logged-in business user lacks PFCG authorization object `S_SERVICE` '
                    'for the requested OData V4 service inside S/4HANA.'
                ),
                "B": (
                    'The BTP Destination `Proxy Type` was left as `Internet` instead of '
                    '`OnPremise` when creating the Work Zone runtime destination.'
                ),
                "C": (
                    '`icm/HTTPS/trust_client_with_issuer` and/or `trust_client_with_subject` '
                    'do not exactly match the DN order, spacing, or casing of Cloud '
                    "Connector's System Cert."
                ),
                "D": (
                    'The S/4HANA `CERTRULE` configuration table exceeded its maximum capacity '
                    'of 500 active employee email mappings.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'ICM performs strict DN comparison against '
                '`icm/HTTPS/trust_client_with_issuer` and '
                '`icm/HTTPS/trust_client_with_subject` before accepting a forwarded '
                'short-lived user certificate from Cloud Connector. Even minor formatting or '
                'attribute-order mismatches cause ICM to reject the forwarded certificate.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'In a different troubleshooting incident, `SMICM` confirms that S/4HANA '
                'accepted the forwarded short-lived X.509 certificate '
                '(`CN=a.hassan@enoc.example`) from Cloud Connector, yet logon still fails with '
                "'Logon with X.509 certificate failed—multiple users found'. What data-hygiene "
                'defect in S/4HANA `SU01` caused this failure?'
            ),
            "options": {
                "A": (
                    'Multiple active `SU01` accounts share `a.hassan@enoc.example` (e.g., '
                    'regular ID and firefighter/test ID), making `CERTRULE` email resolution '
                    'ambiguous.'
                ),
                "B": (
                    'The Cloud Connector System Certificate expired five minutes earlier, '
                    'causing ICM to reject all forwarded certificates.'
                ),
                "C": (
                    "The user's corporate IAS profile has MFA enabled, causing Cloud Connector "
                    'to mint two conflicting X.509 certificates per request.'
                ),
                "D": (
                    'S/4HANA `CERTRULE` parser rejects email addresses that contain a dot '
                    'before the `@` symbol unless escaped with backslashes.'
                ),
            },
            "correct": 'A',
            "explanation": (
                '`CERTRULE` requires a strictly 1:1 unique match between the extracted X.509 '
                'attribute and an S/4HANA `SU01` user. Duplicate email addresses across '
                'multiple `SU01` records cause ambiguous mapping failures—making either strict '
                'email uniqueness or mapping via an immutable unique identifier (like '
                '`login_name`/employee ID) essential.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise has a custom CAP app in BTP Cloud Foundry that calls S/4HANA '
                'Private Edition via Principal Propagation. While interactive requests from '
                'logged-in Fiori users succeed, a nightly scheduled batch job triggered by SAP '
                'Job Scheduling Service fails with an authentication error when attempting to '
                'use the exact same `PrincipalPropagation` destination. Why does this fail and '
                'what is the proper design?'
            ),
            "options": {
                "A": (
                    'SAP Cloud Connector automatically pauses its Principal Propagation CA '
                    'signing engine during overnight maintenance windows.'
                ),
                "B": (
                    'SAP Job Scheduling Service runs on legacy SAP BTP Neo, which cannot '
                    'invoke Cloud Foundry `OnPremise` destinations.'
                ),
                "C": (
                    'S/4HANA `CERTRULE` explicitly rejects X.509 certificate logons whenever '
                    'the client HTTP User-Agent indicates a background scheduler.'
                ),
                "D": (
                    '`PrincipalPropagation` needs an interactive user JWT; unattended batch '
                    'jobs lack a human session and require a separate least-privilege '
                    'technical destination.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Principal Propagation depends on an incoming user JWT from an authenticated '
                'human session. Unattended background jobs (like SAP Job Scheduling Service '
                'triggers) lack a human user token and require a separate least-privilege '
                'technical destination.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A security architect is designing Principal Propagation for RFC calls (not '
                "HTTP) from SAP BTP, ABAP environment ('Steampunk') through Cloud Connector to "
                'S/4HANA Cloud Private Edition. What backend S/4HANA capability is mandatory '
                'for RFC Principal Propagation that differs from plain HTTPS ICM '
                'configuration?'
            ),
            "options": {
                "A": (
                    'Setting `icm/HTTPS/verify_client = 2` on HTTPS port 44300, because all '
                    'RFC calls from Steampunk pass exclusively through S/4HANA ICM.'
                ),
                "B": (
                    'Importing classic SAP GUI SSO2 logon tickets via `STRUSTSSO2` without '
                    'activating SNC or X.509 certificate mapping.'
                ),
                "C": (
                    'Enabling SNC on S/4HANA (`STRUST` SNC PSE plus `VUSREXTID`/`CERTRULE` '
                    'X.509 mapping) and configuring Cloud Connector with `RFC SNC` + X.509 '
                    'Principal Propagation.'
                ),
                "D": (
                    'Setting profile parameter `auth/rfc_authority_check = 0` so Cloud '
                    'Connector can assert arbitrary user IDs over cleartext RFC.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'RFC Principal Propagation does not pass through ICM; it requires Secure '
                'Network Communications (SNC) configured on both S/4HANA and Cloud Connector '
                '(`RFC SNC`), trusting the Cloud Connector CA in the S/4HANA SNC PSE and '
                'mapping the X.509 SNC subject to `SU01` users.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'In SAP Cloud Connector, an administrator wants to verify that the Principal '
                'Propagation Subject Pattern (`CN=${login_name}, O=ENOC`) generates a valid '
                'X.509 certificate and that S/4HANA `CERTRULE` maps it to the right `SU01` '
                'user—before deploying any CAP or Work Zone app. Which built-in Cloud '
                'Connector and S/4HANA diagnostic pair makes this verification fast and '
                'repeatable?'
            ),
            "options": {
                "A": (
                    "Use Cloud Connector's 'Create Sample Certificate' utility for a test "
                    "user, then upload it into S/4HANA `CERTRULE` -> 'Test Rule' to confirm "
                    '1:1 resolution.'
                ),
                "B": (
                    'Activate `SCMON` in S/4HANA Production and wait 30 days to inspect '
                    'whether `SUSG` aggregates any certificate mapping exceptions.'
                ),
                "C": (
                    'Restart the S/4HANA HANA database tenant and inspect `SM21` system logs '
                    'for startup Cloud Connector certificate validation banners.'
                ),
                "D": (
                    'Run ICMP `ping` and `traceroute` from the Cloud Connector Linux shell '
                    'against the internal S/4HANA application-server IP address.'
                ),
            },
            "correct": 'A',
            "explanation": (
                "Cloud Connector's 'Create Sample Certificate' utility lets administrators "
                'generate a sample short-lived certificate using the exact configured Subject '
                'Pattern and CA, which can be tested immediately inside S/4HANA `CERTRULE` to '
                'validate deterministic `SU01` mapping before app rollout.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An organization uses SAP Cloud Identity Services (IAS) as a corporate IdP '
                'proxy in front of Microsoft Entra ID. Principal Propagation to S/4HANA fails '
                'for newly hired employees even though their accounts exist in Entra ID, IAS, '
                "and S/4HANA. Investigation shows the BTP subaccount's Trust Configuration "
                "still has 'Available for User Logon' enabled on the default SAP ID Service "
                '(`accounts.sap.com`) instead of routing business users exclusively through '
                'the custom IAS tenant. Why does logging in via the default SAP ID Service '
                'break Principal Propagation?'
            ),
            "options": {
                "A": (
                    'The default SAP ID Service (`accounts.sap.com`) fails to set HTTPS '
                    'session cookies in modern Chromium-based corporate browsers.'
                ),
                "B": (
                    "Cloud Connector trusts the subaccount's custom IAS tenant and expects its "
                    'user attributes; logging in via `accounts.sap.com` breaks issuer trust '
                    'and `CERTRULE`.'
                ),
                "C": (
                    'The default SAP ID Service encrypts SAML assertions using a legacy Neo '
                    'signing key incompatible with Multi-Cloud destinations.'
                ),
                "D": (
                    'Cloud Connector automatically rejects `accounts.sap.com` tokens during '
                    'business hours unless `CERTRULE` runs in debug mode.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'For production Principal Propagation, business users must authenticate '
                "through the customer's trusted SAP Cloud Identity Services (IAS) tenant (with "
                'default SAP ID Service disabled for business user logon on the subaccount) so '
                'Cloud Connector trusts the token issuer and receives the expected corporate '
                'user attributes.'
            ),
        },
    ],
    "3.7": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An energy enterprise already uses Microsoft Entra ID (Azure AD) as its '
                'corporate identity provider and is onboarding SAP BTP (Work Zone, CAP apps, '
                'Integration Suite) alongside S/4HANA Cloud Private Edition. Why does SAP '
                'recommend placing SAP Cloud Identity Services — Identity Authentication (IAS) '
                'as an identity proxy between BTP/SAP cloud apps and Microsoft Entra ID '
                'instead of wiring every BTP subaccount directly to Entra ID?'
            ),
            "options": {
                "A": (
                    'IAS acts as a unified SAP SSO broker proxying to Entra ID, providing SAP '
                    'Global User IDs, conditional auth (internal vs external), and easy BTP '
                    'trust.'
                ),
                "B": (
                    'Microsoft Entra ID lacks native support for SAML 2.0 and OpenID Connect '
                    'protocols when federating with enterprise cloud platforms.'
                ),
                "C": (
                    'IAS replaces Microsoft Entra ID completely by deleting on-premise Active '
                    'Directory groups and migrating Windows workstation logins to BTP.'
                ),
                "D": (
                    'SAP BTP Cloud Foundry containers refuse to boot unless every employee '
                    'logs in with a classic S/4HANA SAP GUI dialog password.'
                ),
            },
            "correct": 'A',
            "explanation": (
                "SAP Cloud Identity Services (IAS) serves as SAP's strategic identity hub: it "
                'proxies authentication cleanly to corporate IdPs like Entra ID, emits '
                'consistent SAP Global User IDs across SAP cloud products, supports '
                'conditional authentication for mixed internal/external users, and streamlines '
                'BTP trust.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A Basis administrator is explaining the distinct responsibilities of the two '
                'core services inside SAP Cloud Identity Services—Identity Authentication '
                '(IAS) and Identity Provisioning (IPS)—to a security review board. Which '
                'description accurately differentiates IAS from IPS?'
            ),
            "options": {
                "A": (
                    'IAS governs S/4HANA ABAP workbench transports in `STMS`, whereas IPS '
                    'manages mutual-TLS certificates for SAP Cloud Connector tunnels.'
                ),
                "B": (
                    'IAS and IPS are deprecated legacy Neo services that have been superseded '
                    'by local `SU01` user maintenance inside S/4HANA Private Edition.'
                ),
                "C": (
                    'IAS handles real-time SSO authentication (SAML/OIDC), MFA, and corporate '
                    'IdP proxying, whereas IPS automates user/group lifecycle provisioning.'
                ),
                "D": (
                    'IPS renders interactive browser login pages and MFA prompts, whereas IAS '
                    'executes nightly CSV batch imports into SAP HANA tables.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Identity Authentication (IAS) governs authentication, SSO, MFA, and IdP '
                'proxying at login time; Identity Provisioning (IPS) automates user and group '
                'lifecycle provisioning across source directories (e.g., Entra ID, '
                'SuccessFactors) and target SAP/BTP systems.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'In the SAP BTP Cockpit under Security -> Trust Configuration, an '
                'administrator sees both the default SAP ID Service (`accounts.sap.com`) and '
                "the customer's custom IAS tenant. SAP distinguishes between **Platform "
                'Users** and **Business Users**. Which statement correctly reflects this '
                'separation?'
            ),
            "options": {
                "A": (
                    'Business users sign into BTP Cockpit to allocate Global Account quotas, '
                    'while platform users are restricted to opening Fiori tiles.'
                ),
                "B": (
                    'Platform users administer BTP accounts/spaces via Cockpit and CLI, '
                    'whereas business users consume deployed apps authenticated via the '
                    "subaccount's IAS."
                ),
                "C": (
                    'Platform users and business users must always share a single anonymous '
                    'service account with identical administrative privileges.'
                ),
                "D": (
                    'Business users must authenticate exclusively through default '
                    '`accounts.sap.com` and are prohibited from using corporate IAS tenants.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'SAP BTP cleanly separates Platform Users (BTP Cockpit/CLI admins and '
                'developers managing the platform) from Business Users (end users accessing '
                "subscribed and custom apps via the subaccount's trusted corporate IAS "
                'identity provider).'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An enterprise has 4,000 employees managed in Microsoft Entra ID whose '
                'departmental security groups should automatically drive BTP Role Collection '
                'assignments across DEV, QAS, and PRD subaccounts, and immediately revoke '
                'access when an employee leaves the company. How should Identity Provisioning '
                '(IPS) be configured to automate this lifecycle?'
            ),
            "options": {
                "A": (
                    'Export a weekly CSV from Entra ID and have the BTP admin manually add or '
                    "delete user emails inside each subaccount's Users view."
                ),
                "B": (
                    'Assign the `Subaccount Administrator` role collection to every employee '
                    'so staff can self-assign BTP application permissions as needed.'
                ),
                "C": (
                    'Configure SAP Cloud Connector to replicate Entra ID user passwords '
                    'nightly into S/4HANA parameter table `TVARVC`.'
                ),
                "D": (
                    'Configure Entra ID as an IPS Source and IAS/BTP XSUAA as IPS Targets via '
                    'SCIM jobs and JSON mappings, binding synced groups to BTP Role '
                    'Collections.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'IPS uses source/target connectors (e.g., Microsoft Entra ID -> IAS / BTP '
                'XSUAA) and declarative JSON read/write transformations to keep users and '
                'groups synchronized automatically, enabling group-based BTP Role Collection '
                'mapping and timely offboarding.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A BTP administrator wants to establish trust between a new Production BTP '
                "subaccount and the customer's SAP Cloud Identity Services (IAS) tenant "
                'without manually exchanging SAML XML metadata files and certificates. Which '
                'BTP Cockpit capability automates this trust setup using OpenID Connect?'
            ),
            "options": {
                "A": (
                    "Download Cloud Connector's `ljs_trace.log` file and upload it into the "
                    'IAS Admin Console under Tenant Branding settings.'
                ),
                "B": (
                    'Execute transaction `SAML2` inside S/4HANA Private Edition and import its '
                    'local PSE certificate into the BTP subaccount.'
                ),
                "C": (
                    "Run the BTP Cockpit 'Establish Trust' wizard in Trust Configuration, "
                    'which automates mutual OpenID Connect (OIDC) trust with the selected IAS '
                    'tenant.'
                ),
                "D": (
                    "Paste the IAS administrator's username and password into the Cloud "
                    "Foundry application's `VCAP_SERVICES` JSON descriptor."
                ),
            },
            "correct": 'C',
            "explanation": (
                "BTP Cockpit's 'Establish Trust' feature automates trust creation between a "
                'BTP subaccount (or Global Account for platform users) and an IAS tenant over '
                'OpenID Connect (OIDC), eliminating manual SAML metadata exchanges and '
                'simplifying certificate lifecycle management.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An oil and gas enterprise runs a BTP side-by-side supplier portal in SAP '
                'Build Work Zone used by both internal procurement staff (who authenticate '
                'against corporate Microsoft Entra ID) and 600 external fuel-transport vendors '
                '(who do not exist in Entra ID). How does IAS support both user populations '
                'cleanly on the same BTP application?'
            ),
            "options": {
                "A": (
                    'Configure IAS Conditional Authentication on the BTP app: route corporate '
                    'domains to Entra ID while authenticating external vendors in IAS with '
                    'MFA.'
                ),
                "B": (
                    'Provision 600 full corporate domain accounts inside internal Microsoft '
                    'Active Directory for all external third-party tanker drivers.'
                ),
                "C": (
                    'Disable authentication on SAP Build Work Zone completely so external fuel '
                    'vendors can submit invoices anonymously without logging in.'
                ),
                "D": (
                    'Deploy two completely separate RISE S/4HANA Private Edition ERP '
                    'landscapes—one dedicated to internal staff and one dedicated to external '
                    'vendors.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'IAS Conditional Authentication lets a single SAP/BTP application delegate '
                'internal users (matched by email domain, IP range, or user group) to the '
                'corporate IdP while authenticating external B2B partners directly in IAS with '
                'MFA—keeping external users out of internal Active Directory.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An enterprise has two IAS tenants provided with its SAP cloud subscriptions: '
                'a Test/Preview IAS tenant and a Production IAS tenant. A consultant suggests '
                'connecting DEV, QAS, and PRD BTP subaccounts all to the single Production IAS '
                'tenant to save setup effort. Why is connecting DEV/QAS to the Test IAS tenant '
                'and PRD strictly to the Production IAS tenant a stronger practice?'
            ),
            "options": {
                "A": (
                    'A Production IAS tenant is technically capped at trusting a single BTP '
                    'subaccount and rejects additional trust relationships.'
                ),
                "B": (
                    'Test IAS tenants operate exclusively on legacy SAP BTP Neo while '
                    'Production IAS tenants operate solely on Multi-Cloud Cloud Foundry.'
                ),
                "C": (
                    'Production IAS tenants cannot proxy SAML or OIDC authentication to '
                    'corporate identity providers such as Microsoft Entra ID.'
                ),
                "D": (
                    'Separating Test IAS (DEV/QAS) from Production IAS (PRD) lets teams '
                    'validate attribute mappings, IPS rules, and cert rotations without '
                    'risking PRD SSO.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Pairing DEV/QAS subaccounts with the Test IAS/IPS tenant and reserving the '
                'Production IAS/IPS tenant exclusively for Production landscapes allows teams '
                'to validate IdP changes, IPS transformation edits, and certificate rotations '
                'safely before touching Production SSO.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'After establishing OIDC trust between a Production BTP subaccount and IAS, '
                'users report that navigating to SAP Build Work Zone shows an unexpected '
                "'Choose Identity Provider' screen listing both 'Default identity provider' "
                '(`accounts.sap.com`) and the corporate IAS tenant—causing confused users to '
                'click the wrong link and fail login. How should the BTP administrator resolve '
                'this?'
            ),
            "options": {
                "A": (
                    'Remove the custom IAS trust configuration and instruct all 3,000 '
                    'employees to register personal SAP Universal ID accounts on '
                    '`accounts.sap.com`.'
                ),
                "B": (
                    "Disable 'Available for User Logon' on default `sap.default` in subaccount "
                    'Trust Configuration so business users route directly to the custom IAS '
                    'tenant.'
                ),
                "C": (
                    'Instruct every employee to bookmark a hidden `?bypass_idp=true` query '
                    'string in their browser to skip the identity chooser.'
                ),
                "D": (
                    'Disable HTTPS TLS on SAP Build Work Zone so the browser skips the '
                    'SAML/OIDC identity provider selection screen.'
                ),
            },
            "correct": 'B',
            "explanation": (
                "Disabling 'Available for User Logon' on the default SAP ID Service in the "
                "subaccount's Trust Configuration removes the IdP chooser prompt and routes "
                'business users seamlessly to the corporate IAS tenant for zero-click SSO.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An IPS administrator configures a sync job from Microsoft Entra ID to IAS and '
                'notices that corporate user attributes (`userPrincipalName` vs `mail` vs '
                '`employeeId`) do not match the exact attribute IAS expects for S/4HANA '
                'Principal Propagation (`login_name`). Where in IPS should the administrator '
                'normalize and transform these user attributes without modifying Entra ID?'
            ),
            "options": {
                "A": (
                    'In IPS Source/Target JSON **Transformations** (read/write JSONPath and '
                    'condition rules), normalizing Entra ID fields cleanly into the target IAS '
                    'SCIM schema.'
                ),
                "B": (
                    'Inside a custom ABAP BAdI in S/4HANA Private Edition that retroactively '
                    'rewrites Microsoft Entra ID user profiles via RFC.'
                ),
                "C": (
                    "By manually editing each employee's JSON user profile in the IAS Admin "
                    'Console every morning after the IPS sync completes.'
                ),
                "D": (
                    'By appending JSONPath attribute-mapping formulas directly inside SAP '
                    "Cloud Connector's subaccount `Location ID` string."
                ),
            },
            "correct": 'A',
            "explanation": (
                'IPS provides declarative JSON Transformations (read transformations on source '
                'systems and write transformations on target systems) to map, filter, '
                'concatenate, or conditionally transform attributes and group memberships '
                'between Entra ID and SAP targets cleanly.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                "A security architect is migrating a BTP Global Account's **Platform Users** "
                '(BTP Cockpit and `btp` CLI administrators) off the default SAP ID Service '
                "onto the customer's corporate IAS tenant so that corporate MFA, Conditional "
                'Access, and immediate offboarding apply to BTP admins too. What critical '
                'precaution must be taken during this cutover?'
            ),
            "options": {
                "A": (
                    'Remove all existing Global Account Administrators before enabling IAS '
                    'trust so the Global Account starts with an empty permission list.'
                ),
                "B": (
                    'Share a single passwordless administrator login across all 20 Basis '
                    'engineers so individual IAS changes cannot trigger lockouts.'
                ),
                "C": (
                    'Verify at least two Global Account Admins authenticate and hold full '
                    'roles via custom IAS (plus break-glass plan) before restricting default '
                    'SAP ID logon.'
                ),
                "D": (
                    'Disable Entra ID MFA permanently for administrators because the `btp` CLI '
                    'cannot complete interactive SSO browser authentication.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Before disabling default SAP ID Service access for Platform Users, '
                'administrators must assign and verify Global Account Administrator roles on '
                'verified IAS-authenticated accounts (with break-glass governance) to prevent '
                'locking the organization out of its own Global Account.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An IPS scheduled job syncs users from Microsoft Entra ID to IAS and from IAS '
                'to an SAP BTP Cloud Foundry XSUAA target. One day, a misconfigured LDAP '
                'filter in Entra ID temporarily returns zero users to IPS. What built-in IPS '
                'safeguard prevents the IPS target sync job from accidentally deleting all '
                '4,000 existing users in IAS and BTP?'
            ),
            "options": {
                "A": (
                    'IPS never deletes user accounts in any target system, meaning offboarded '
                    'employees remain active in IAS and BTP indefinitely.'
                ),
                "B": (
                    'Set target deletion-threshold properties (`ips.delete.threshold.users` / '
                    '`groups`) so IPS aborts automatically if proposed deletions exceed a safe '
                    'cap.'
                ),
                "C": (
                    'Disable scheduled IPS sync jobs permanently and trigger user provisioning '
                    'manually once a year during annual IT audits.'
                ),
                "D": (
                    'Cache a permanent mirror of all 4,000 Entra ID user records inside SAP '
                    "Cloud Connector's local filesystem."
                ),
            },
            "correct": 'B',
            "explanation": (
                'IPS provides deletion-threshold properties (e.g., '
                '`ips.delete.threshold.users` and `ips.delete.threshold.groups`) that act as '
                'circuit breakers, halting a provisioning job automatically if an upstream '
                'source anomaly would cause mass accidental deletions.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A BTP subaccount trusts IAS via OpenID Connect, and an administrator maps an '
                'IAS user group `BTP_FINANCE_APPROVERS` to a BTP Role Collection '
                '`Finance_Invoice_Approver` using Role Collection Mapping rules (assertion '
                'attribute `Groups` = `BTP_FINANCE_APPROVERS`). When a user in that Entra ID / '
                'IAS group logs in, they still receive HTTP 403 Forbidden. Which IAS '
                'application configuration detail is the most common root cause?'
            ),
            "options": {
                "A": (
                    'BTP Role Collections support only direct individual email assignments and '
                    'cannot be mapped dynamically to IAS user groups.'
                ),
                "B": (
                    "SAP Cloud Connector strips the `Groups` assertion claim out of the user's "
                    'browser OIDC token before BTP Work Zone reads it.'
                ),
                "C": (
                    'The business user failed to install SAP GUI 8.00 locally before launching '
                    'the Cloud Foundry web application.'
                ),
                "D": (
                    'The IAS app configuration omitted the `Groups` assertion attribute (or '
                    'the emitted group name/ID casing did not match the BTP Role Collection '
                    'mapping).'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Dynamic Role Collection mapping relies on IAS explicitly emitting the '
                '`Groups` assertion attribute (and matching exact group names/IDs from IAS or '
                'the proxied corporate IdP). Missing assertion attributes or case/ID '
                'mismatches result in empty role assignments and HTTP 403 errors.'
            ),
        },
    ],
    "3.8": [
        {
            "difficulty": 'Foundation',
            "question": (
                'A BTP governance lead notices that developers currently run `cf deploy` '
                'directly from their laptops into DEV, QAS, and Production Cloud Foundry '
                'subaccounts, leaving no formal audit trail, approval gate, or rollback '
                'history. Which SAP BTP service provides governed, auditable promotion of BTP '
                'artifacts across landscape stages?'
            ),
            "options": {
                "A": (
                    'SAP Cloud Connector, which stores versioned `.mtar` archives on its '
                    'Shadow VM and deploys them to Cloud Foundry spaces.'
                ),
                "B": (
                    'SAP Cloud Transport Management (cTMS), providing transport nodes, routes, '
                    'import queues, approvals, and audit logs across DEV, QAS, and PRD.'
                ),
                "C": (
                    'SAP Identity Provisioning Service (IPS), which promotes Multi-Target '
                    'Applications automatically during nightly user-group sync runs.'
                ),
                "D": (
                    'Classic S/4HANA transaction `SE09` operating purely inside ABAP without '
                    'any BTP transport connectivity or destinations.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'SAP Cloud Transport Management (cTMS) brings enterprise change-control '
                'discipline to SAP BTP—supporting transport nodes, routes, approval-gated '
                'import queues, and full audit logs so developers never deploy directly into '
                'QA or Production.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'An integration and BTP platform team wants to standardize change promotion '
                'across its entire BTP footprint using SAP Cloud Transport Management (cTMS). '
                'Which broad set of BTP content types can cTMS natively transport across '
                'subaccounts?'
            ),
            "options": {
                "A": (
                    'Only static HTML/CSS web assets hosted on the deprecated SAP BTP Neo '
                    'environment, excluding Cloud Foundry and Integration Suite.'
                ),
                "B": (
                    'Only classic S/4HANA ABAP Dictionary tables, SAPscript print forms, and '
                    'Dynpro module pools exported from `SE80`.'
                ),
                "C": (
                    'Only SAP Cloud Connector Linux RPM installer binaries and local virtual '
                    'host mapping backup files.'
                ),
                "D": (
                    'Multi-Target Applications (`.mtar`), Integration Suite packages/iFlows, '
                    'Build Work Zone content, Build Process Automation, and BTP ABAP '
                    'components.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'cTMS is a unified BTP transport backbone supporting MTAs (Cloud Foundry / '
                'Kyma), SAP Integration Suite artifacts, SAP Build Work Zone sites/content, '
                'SAP Build Process Automation, SAP Analytics Cloud, and more.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'In SAP Cloud Transport Management, an administrator sets up a three-node '
                'landscape: `DEV_NODE` -> `QAS_NODE` -> `PRD_NODE`. On `DEV_NODE`, the '
                "administrator checks 'Allow Upload to Node' and connects a Transport Route "
                'from `DEV_NODE` to `QAS_NODE` and from `QAS_NODE` to `PRD_NODE`. What is the '
                'exact role of Transport Nodes and Transport Routes in cTMS?'
            ),
            "options": {
                "A": (
                    'Transport Nodes represent target runtime endpoints via Destinations, '
                    'while Transport Routes define the directional promotion flow between node '
                    'queues.'
                ),
                "B": (
                    'Transport Nodes are physical Linux appliances deployed in the corporate '
                    'DMZ, and Transport Routes are firewall BGP peering tables.'
                ),
                "C": (
                    'Transport Nodes correspond to individual developer user IDs, and '
                    'Transport Routes email zipped binaries to project managers for approval.'
                ),
                "D": (
                    'Transport Nodes store encrypted HANA database backups, and Transport '
                    'Routes replicate S/4HANA financial line items across data centers.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'In cTMS, each Transport Node maps to a specific BTP target endpoint via a '
                'Destination (with optional upload/import settings), and Transport Routes '
                'connect nodes sequentially so successful imports into one stage queue '
                'transport requests cleanly into downstream stages.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A DevOps engineer configures a pipeline in SAP Continuous Integration and '
                'Delivery (CI/CD) for a Fiori Elements + CAP application so that every merge '
                'to the `main` branch builds an immutable `.mtar` archive, runs automated '
                'tests, and hands off deployment to SAP Cloud Transport Management (cTMS). '
                'What happens at the handoff step between SAP CI/CD and cTMS?'
            ),
            "options": {
                "A": (
                    'SAP CI/CD bypasses cTMS completely and deploys the `.mtar` straight into '
                    'Production Cloud Foundry without creating an audit trail.'
                ),
                "B": (
                    'SAP CI/CD converts the Node.js `.mtar` archive into an S/4HANA ABAP '
                    'workbench transport request inside transaction `SE10`.'
                ),
                "C": (
                    'SAP CI/CD uses a cTMS service key to upload the `.mtar` to the export '
                    'node and queue a transport request into downstream QA/PRD nodes.'
                ),
                "D": (
                    'SAP CI/CD emails the compiled `.mtar` file to Basis engineers to upload '
                    'manually through SAP Cloud Connector.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Combining SAP CI/CD with cTMS gives the best of both worlds: CI/CD automates '
                'build, lint, test, and `.mtar` packaging, then uploads the immutable artifact '
                'into cTMS via service key so release managers control QA and Production '
                'imports with full auditability.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An S/4HANA Cloud Private Edition customer runs hybrid changes where a single '
                'business feature spans both an S/4HANA on-stack ABAP Cloud OData service '
                '(transported via CTS) and a BTP CAP/Fiori app or Integration Suite iFlow '
                '(transported via cTMS). The Change Advisory Board insists that both halves be '
                'tracked, approved, and deployed together under one change record. Which SAP '
                'change-control integrations support this hybrid orchestration?'
            ),
            "options": {
                "A": (
                    'Hybrid orchestration is unsupported—S/4HANA CTS transports and BTP cTMS '
                    'changes must always be coordinated via disconnected spreadsheets.'
                ),
                "B": (
                    'Import the BTP `.mtar` binary directly into S/4HANA transaction `STMS` as '
                    'an ABAP transport without running cTMS.'
                ),
                "C": (
                    'Package S/4HANA ABAP classes into Cloud Foundry containers and deploy '
                    'both halves using `cf push` from a developer laptop.'
                ),
                "D": (
                    'Integrate cTMS with **SAP Cloud ALM (Deployment Management / Features)** '
                    'or **CTS+ / Solution Manager ChaRM** to bundle CTS and cTMS transports '
                    'together.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'cTMS integrates natively with SAP Cloud ALM (Features/Deployments) as well as '
                'classic CTS+ and Solution Manager ChaRM, letting organizations bundle S/4HANA '
                'ABAP CTS transports and BTP cTMS transports into unified, synchronized '
                'releases.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'When configuring a `QAS_NODE` in SAP Cloud Transport Management, an '
                "administrator notices the 'Forward Mode' setting with options `Auto` and "
                "`Manual` (and 'Notification' options). When should `Forward Mode = Auto` "
                'versus `Manual` be selected on a QA transport node leading to Production?'
            ),
            "options": {
                "A": (
                    '`Auto` deploys the artifact straight into Production with zero operator '
                    'review, whereas `Manual` deletes the request after QA import.'
                ),
                "B": (
                    "`Auto` queues the request into PRD's import queue right after QA import "
                    '(still awaiting PRD import), whereas `Manual` waits for explicit UAT '
                    'forward.'
                ),
                "C": (
                    '`Manual` forces developers to recompile a brand-new `.mtar` archive from '
                    'source code before forwarding to the Production node.'
                ),
                "D": (
                    '`Auto` and `Manual` toggle only whether cTMS sends summary alert emails '
                    'in plain text or formatted HTML.'
                ),
            },
            "correct": 'B',
            "explanation": (
                "In cTMS, forwarding places a transport request into the next node's import "
                'queue—it does not auto-import into Production. Choosing `Manual` forward on '
                'QA keeps untested or failed QA transports out of the Production queue until '
                'UAT sign-off is complete.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A Basis/BTP architect is deciding which BTP subaccount should host the '
                'central SAP Cloud Transport Management (cTMS) service subscription for an '
                'enterprise running DEV, QAS, and PRD subaccounts across multiple projects. '
                "What is SAP's recommended placement for cTMS?"
            ),
            "options": {
                "A": (
                    'Subscribe to three separate cTMS instances inside DEV, QAS, and PRD '
                    'subaccounts and synchronize transport queues manually.'
                ),
                "B": (
                    'Host cTMS inside a developer Sandbox subaccount where every engineer '
                    'holds full `Administrator` and `ImportOperator` permissions.'
                ),
                "C": (
                    'Host cTMS in a dedicated central **Operations / Platform** subaccount '
                    'separate from app runtimes, enforcing strict developer/operator role '
                    'separation.'
                ),
                "D": (
                    'Install cTMS directly inside the S/4HANA Cloud Private Edition ABAP stack '
                    'so it shares the ERP database.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Placing cTMS in a dedicated central Operations/Platform subaccount enforces '
                'strict segregation of duties (developers cannot approve or import into '
                'Production), centralizes landscape routes, and prevents app-subaccount '
                'changes from disrupting the transport hub.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An integration developer builds an SAP Integration Suite package with three '
                'iFlows in the DEV Integration Suite tenant and wants to transport it to QAS '
                'and PRD using SAP Cloud Transport Management (cTMS) rather than manually '
                'exporting and importing `.zip` files. What configuration links Integration '
                'Suite to cTMS?'
            ),
            "options": {
                "A": (
                    'Enable Transport Management mode in Integration Suite settings with a '
                    'cTMS destination/service key, and map QAS/PRD Integration Suite nodes in '
                    'cTMS.'
                ),
                "B": (
                    'Repackage every Integration Suite iFlow manually into a Cloud Foundry '
                    'Node.js `.mtar` archive before uploading it to cTMS.'
                ),
                "C": (
                    'Connect Integration Suite directly to S/4HANA `STMS` over RFC SNC while '
                    'bypassing cTMS transport nodes entirely.'
                ),
                "D": (
                    'Disable package versioning in Integration Suite DEV so cTMS overwrites '
                    'Production iFlows directly from live drafts.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'SAP Integration Suite integrates natively with cTMS: once Transport '
                'Management mode is enabled in Integration Suite settings with a cTMS '
                "destination, developers click 'Transport' on a versioned package in DEV to "
                'send it straight into the cTMS QAS/PRD pipeline.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A CAP/Fiori `.mtar` archive promoted via SAP Cloud Transport Management needs '
                'different Cloud Foundry memory allocations (`512M` in DEV vs `2G` and '
                '`instances: 2` in PRD) and environment-specific route hostnames without '
                'rebuilding separate `.mtar` files per stage. How does cTMS handle '
                'stage-specific deployment overrides cleanly?'
            ),
            "options": {
                "A": (
                    'Unzip the `.mtar` archive on the Production server, hand-edit `mtad.yaml` '
                    'with a text editor, and re-zip it before import.'
                ),
                "B": (
                    'Attach stage-specific **MTA Extension Descriptors (`.mtaext`)** to each '
                    'target Transport Node in cTMS so Deploy Service merges overrides at '
                    'import.'
                ),
                "C": (
                    'Run `cf scale` manually after every automated cTMS Production import, '
                    'accepting temporary memory under-sizing during cutover.'
                ),
                "D": (
                    'Force DEV, QAS, and PRD to run identical `2G` / 2-instance Production '
                    'allocations, burning excess BTPEA credits in non-prod.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'cTMS supports uploading node-specific MTA Extension Descriptors (`.mtaext`) '
                'per target Transport Node. During import, the Cloud Foundry Deploy Service '
                "applies the target stage's `.mtaext` overrides (memory, instance count, "
                'routes, parameters) onto the same immutable `.mtar` archive.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'During a Production release weekend, an import of a CAP `.mtar` via cTMS into '
                '`PRD_NODE` fails halfway through with a Cloud Foundry Deploy Service error. '
                'The release manager wants to diagnose the exact failure and verify whether '
                'any partial state was left behind. Where does cTMS store actionable '
                'deployment diagnostics?'
            ),
            "options": {
                "A": (
                    'cTMS purges deployment logs automatically whenever an import fails, '
                    'forcing Basis to recreate the issue locally in DEV.'
                ),
                "B": (
                    'Cloud Foundry deployment traces from cTMS are written exclusively into '
                    'S/4HANA ABAP application log transaction `SLG1`.'
                ),
                "C": (
                    'Failed import details are hidden from customers and can only be retrieved '
                    'by opening a Priority-1 SAP Support incident.'
                ),
                "D": (
                    'In cTMS **Transport Action Logs** on the node queue/history, capturing '
                    'Deploy Service output, operator ID, timestamps, and MTA operation IDs.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Every cTMS export, forward, and import produces an immutable Transport Action '
                'Log recording the triggering user, timestamps, target Deploy Service '
                'execution trace, and exact error messages—providing both rapid '
                'troubleshooting and full change-audit evidence.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                "An auditor reviewing an oil and gas enterprise's BTP change-control process "
                'discovers that the same developer who commits CAP code to Git also holds the '
                '`ImportOperator` and `Administrator` roles in cTMS for `PRD_NODE`. Which cTMS '
                'role-separation design satisfies segregation-of-duties (SoD) audit '
                'requirements?'
            ),
            "options": {
                "A": (
                    'Limit developers to `ExportOperator`/CI upload (or `Viewer`), restrict '
                    '`PRD_NODE` `ImportOperator` to independent Release/Basis Operators, and '
                    'isolate `Administrator`.'
                ),
                "B": (
                    'Delete all cTMS role collections and share one global cTMS service key '
                    'JSON in the project chat channel for convenience.'
                ),
                "C": (
                    'Grant `Administrator` to every developer across DEV, QAS, and PRD so any '
                    'team member can hotfix failed imports immediately.'
                ),
                "D": (
                    'Decommission cTMS completely and revert to manual developer `cf push` '
                    'deployments logged in an informal chat thread.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'cTMS provides granular role templates (`Administrator`, `ExportOperator`, '
                '`ImportOperator`, `TransportOperator`, `Viewer`) so organizations can enforce '
                'strict segregation of duties between code authors, QA approvers, and '
                'Production deployment operators.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A customer integrates SAP Cloud ALM with SAP Cloud Transport Management '
                '(cTMS) and S/4HANA CTS to orchestrate monthly releases. A developer creates a '
                'BTP transport request directly inside cTMS without linking it to an approved '
                'Cloud ALM Feature, and then tries to import it into `PRD_NODE`. How does '
                'integrating cTMS with Cloud ALM (or ChaRM) tighten Production governance?'
            ),
            "options": {
                "A": (
                    'SAP Cloud ALM automatically deletes the target BTP subaccount whenever an '
                    'unlinked transport request appears in cTMS.'
                ),
                "B": (
                    'SAP Cloud ALM disables cTMS completely and transfers `.mtar` archives '
                    'into Production Cloud Foundry over raw SSH.'
                ),
                "C": (
                    'With `PRD_NODE` governed by Cloud ALM Deployment Management (and direct '
                    'cTMS imports restricted), PRD deploys only approved Features synced with '
                    'CTS.'
                ),
                "D": (
                    'SAP Cloud ALM converts cTMS into an unauthenticated open queue so urgent '
                    'changes bypass QA testing and approvals.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Orchestrating cTMS through SAP Cloud ALM Features centralizes approval '
                'workflows, links transports to business requirements and test evidence, and '
                'ensures S/4HANA CTS and BTP cTMS changes deploy into Production together only '
                'when formally approved.'
            ),
        },
    ],
    "3.9": [
        {
            "difficulty": 'Foundation',
            "question": (
                'An enterprise migrating to RISE with SAP S/4HANA Cloud Private Edition plus '
                'SAP BTP (Integration Suite, Work Zone, CAP apps) wants a cloud-native '
                'operations and monitoring cockpit without sizing, patching, and hosting an '
                'on-premise SAP Solution Manager server. Why is SAP Cloud ALM the strategic '
                'default for RISE customers?'
            ),
            "options": {
                "A": (
                    'SAP Cloud ALM is a customer-installed ABAP add-on that runs inside the '
                    'Production S/4HANA Private Edition HANA database.'
                ),
                "B": (
                    'SAP Cloud ALM monitors only third-party network switches and lacks native '
                    'collectors for S/4HANA Private Edition or Integration Suite.'
                ),
                "C": (
                    'SAP Cloud ALM is a SaaS platform included with RISE/cloud subscriptions '
                    'providing turnkey Operations monitoring across S/4HANA and BTP with zero '
                    'hosting.'
                ),
                "D": (
                    'SAP Cloud ALM replaces SAP HANA Cloud as the primary transactional '
                    'database storing business documents for BTP CAP applications.'
                ),
            },
            "correct": 'C',
            "explanation": (
                "SAP Cloud ALM is SAP's cloud-native SaaS ALM platform included with RISE with "
                'SAP and SAP cloud subscriptions. It requires zero customer server hosting and '
                'monitors hybrid S/4HANA Private Edition and SAP BTP landscapes end to end.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'During hypercare after an S/4HANA Cloud Private Edition + SAP Integration '
                'Suite go-live, the run-support team needs one unified dashboard to track '
                'failed Integration Suite iFlows, stuck S/4HANA IDocs, failed OData/SOAP '
                'calls, and BTP CAP HTTP exceptions end to end. Which SAP Cloud ALM for '
                'Operations capability is purpose-built for this?'
            ),
            "options": {
                "A": (
                    'Integration & Exception Monitoring, tracking end-to-end message flows and '
                    'exceptions across Integration Suite, S/4HANA (IDoc/OData/SOAP/RFC), and '
                    'BTP.'
                ),
                "B": (
                    'Health Monitoring, which collects only server CPU, RAM, and filesystem '
                    'utilization without inspecting integration message payloads or errors.'
                ),
                "C": (
                    'Business Process Monitoring, which records only desktop SAP GUI '
                    'keystrokes without monitoring Integration Suite iFlows or OData calls.'
                ),
                "D": (
                    'Synthetic User Monitoring, which pings external marketing homepages every '
                    'hour without tracking S/4HANA IDocs or BTP exceptions.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Integration & Exception Monitoring in SAP Cloud ALM gives operations teams '
                'centralized visibility into message flows and technical exceptions across SAP '
                'Integration Suite, S/4HANA Private Edition interfaces (IDoc, OData, SOAP, '
                'bgRFC), and BTP services.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'An operations manager wants proactive visibility into critical nightly '
                'billing runs, S/4HANA background/application jobs, SAP BTP Job Scheduling '
                'Service tasks, and scheduled Integration Suite triggers—receiving alerts if a '
                'job fails, runs too long, or fails to start on schedule. Which SAP Cloud ALM '
                'capability monitors these workloads?'
            ),
            "options": {
                "A": (
                    'Real User Monitoring (RUM), which measures live browser UI response times '
                    'rather than scheduled background batch executions.'
                ),
                "B": (
                    'Configuration & Security Analysis, which audits static profile parameters '
                    'and security notes rather than job runtimes.'
                ),
                "C": (
                    'Landscape Management Service (LMS), which registers managed cloud tenants '
                    'and systems rather than monitoring job failures.'
                ),
                "D": (
                    'Job & Automation Monitoring, tracking aborts, start delays, and runtimes '
                    'across S/4HANA jobs, Application Jobs, and BTP Job Scheduling.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Job & Automation Monitoring in SAP Cloud ALM provides unified oversight of '
                'scheduled executions—detecting aborts, start delays, and runtime anomalies '
                'across S/4HANA ABAP jobs, Application Jobs, SAP Build Process Automation, and '
                'BTP Job Scheduling Service.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A functional operations lead notices that technical monitoring shows all '
                'servers, HANA memory, and iFlows are green, yet fuel-retail customers are '
                'complaining that 140 completed deliveries have not been billed for three days '
                'due to a pricing-block configuration issue. Which SAP Cloud ALM for '
                'Operations app surfaces business-level process backlogs like overdue unbilled '
                'deliveries or stuck purchase orders?'
            ),
            "options": {
                "A": (
                    'Health Monitoring, which focuses on HANA CPU threads, disk thresholds, '
                    'and application-server availability metrics.'
                ),
                "B": (
                    'Business Process Monitoring (BPMon), continuously measuring domain KPIs '
                    'such as unbilled deliveries, billing blocks, and overdue PO approvals.'
                ),
                "C": (
                    'SAP Cloud Transport Management Action Logs, which record `.mtar` '
                    'deployment timestamps across BTP transport nodes.'
                ),
                "D": (
                    'SAP Cloud Connector Audit Logs, which capture reverse-tunnel logins and '
                    'virtual host configuration edits.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Business Process Monitoring in SAP Cloud ALM bridges the gap between green IT '
                'infrastructure and business health by tracking domain KPIs (order blocks, '
                'unbilled deliveries, stuck approvals) and alerting process owners before SLA '
                'breaches escalate.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A Basis lead is onboarding an SAP S/4HANA Cloud Private Edition 2023 system '
                'and three SAP BTP subaccounts into SAP Cloud ALM for Operations. Where in SAP '
                'Cloud ALM are managed cloud services and on-premise/Private Edition systems '
                'registered, and how does S/4HANA Private Edition push telemetry into Cloud '
                'ALM?'
            ),
            "options": {
                "A": (
                    'Register systems in **Landscape Management (LMS)**; BTP services '
                    'auto-sync while S/4HANA connects outbound over HTTPS via `/SDF/ALM_SETUP` '
                    'and a Service Key.'
                ),
                "B": (
                    'Install legacy Java Diagnostics Agents on every S/4HANA server and open '
                    'inbound firewall port 3200 from SAP Cloud ALM.'
                ),
                "C": (
                    'Export `ST03N` workload CSV files manually every hour from S/4HANA and '
                    'upload them into Cloud ALM via browser.'
                ),
                "D": (
                    'S/4HANA Private Edition cannot connect to SAP Cloud ALM because Cloud ALM '
                    'monitors only S/4HANA Cloud Public Edition.'
                ),
            },
            "correct": 'A',
            "explanation": (
                "SAP Cloud ALM's Landscape Management Service (LMS) manages both cloud tenants "
                '(auto-discovered from SAP) and ABAP/Private Edition systems (configured via '
                '`/SDF/ALM_SETUP` using an outbound HTTPS OAuth connection with a Cloud ALM '
                'Service Key—requiring no legacy Diagnostics Agents).'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'During Production operations, an enterprise wants SAP Cloud ALM not only to '
                'display red alerts inside its own dashboard, but also to automatically create '
                "Priority-2 incidents in the company's ServiceNow ITSM platform and post "
                'notifications to a Microsoft Teams operations channel whenever a critical '
                'Integration Suite iFlow fails or an S/4HANA certificate nears expiry. Which '
                'SAP Cloud ALM Operations framework powers this automated event routing?'
            ),
            "options": {
                "A": (
                    'SAP Cloud Connector Service Channels, which tunnel on-premise TCP sockets '
                    'upward into BTP services.'
                ),
                "B": (
                    'Manual daily screenshot exports from Health Monitoring emailed by L1 '
                    'operators to the ServiceNow help desk.'
                ),
                "C": (
                    'Intelligent Event Processing and **Alert/External API Management** '
                    '(webhooks, ServiceNow ITSM ticket creation, chat alerts, and Operation '
                    'Flows).'
                ),
                "D": (
                    'Classic S/4HANA transaction `SPDD`, which routes DDIC adjustment warnings '
                    'to external ticketing platforms.'
                ),
            },
            "correct": 'C',
            "explanation": (
                "SAP Cloud ALM's Intelligent Event Processing and Alert/Notification framework "
                'lets teams define event reactions—sending emails/chat alerts, invoking '
                'webhooks to create ServiceNow/Jira tickets, or triggering automated Operation '
                'Flows.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'Users across regional retail depots complain that the Manage Sales Orders '
                'Fiori app accessed via SAP Build Work Zone feels slow every morning at 09:00, '
                'and operations needs to distinguish whether the latency occurs in the '
                'browser/network, SAP BTP App Router, or S/4HANA OData backend—and also run '
                'continuous 24x7 availability checks from outside. Which pair of SAP Cloud ALM '
                'Operations apps addresses both real user telemetry and proactive scripted '
                'availability checks?'
            ),
            "options": {
                "A": (
                    'Job & Automation Monitoring paired with Business Process Monitoring, '
                    'which track background batch jobs and order backlogs.'
                ),
                "B": (
                    '**Real User Monitoring (RUM)** (live browser/BTP/S/4HANA hop latency) '
                    'paired with **Synthetic User Monitoring (SUM)** (proactive scripted '
                    'checks).'
                ),
                "C": (
                    'Health Monitoring paired with ABAP Test Cockpit (ATC), which inspect '
                    'server memory and static ABAP syntax compliance.'
                ),
                "D": (
                    'Custom Code Migration app paired with Identity Provisioning Service '
                    '(IPS), which scope ECC code and synchronize user groups.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Real User Monitoring (RUM) breaks down live end-user Fiori/BTP/S/4HANA '
                'request latency across frontend, network, and backend layers, while Synthetic '
                'User Monitoring (SUM) proactively executes scripted user journeys to detect '
                'availability or performance regressions before users report them.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A BTP operations engineer needs to monitor expiring TLS certificates, SAP '
                'HANA Cloud CPU/memory/disk saturation, Cloud Foundry application crashes, and '
                'S/4HANA ABAP instance availability across the entire hybrid landscape in one '
                'place. Which SAP Cloud ALM for Operations app provides these technical '
                'infrastructure and service metrics?'
            ),
            "options": {
                "A": (
                    'Business Process Monitoring, which tracks functional order-to-cash and '
                    'procure-to-pay document backlogs rather than infrastructure metrics.'
                ),
                "B": (
                    'Integration & Exception Monitoring, which tracks iFlow messages and IDoc '
                    'payload failures rather than CPU, disk, or certificate expiry.'
                ),
                "C": (
                    'SAP Business Accelerator Hub, which publishes API specifications rather '
                    'than monitoring live Production system health.'
                ),
                "D": (
                    'Health Monitoring, tracking availability, CPU/memory/storage, HANA DB '
                    'status, Cloud Foundry crashes, and certificate expirations across hybrid '
                    'landscapes.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Health Monitoring in SAP Cloud ALM aggregates technical health '
                'metrics—availability, CPU/memory/disk usage, HANA status, Cloud Foundry/Kyma '
                'app metrics, and certificate expirations—across both S/4HANA Private Edition '
                'and BTP services.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise monitoring a hybrid S/4HANA Private Edition + Integration Suite '
                "+ BTP CAP landscape in SAP Cloud ALM reports 'alert fatigue': operations "
                'receives 400 minor warning emails per day for transient network blips and '
                'non-critical DEV/QAS job failures, causing real Production P1 outages to get '
                'buried. How should the Cloud ALM Operations lead redesign alerting?'
            ),
            "options": {
                "A": (
                    'Disable all SAP Cloud ALM alert subscriptions permanently and rely solely '
                    'on business users phoning the service desk.'
                ),
                "B": (
                    'Forward all 400 daily warning emails directly to executive leadership so '
                    'every transient warning receives immediate escalation.'
                ),
                "C": (
                    'Separate PRD vs non-prod alerting, tune thresholds and duration windows, '
                    'deduplicate correlated events, and route only actionable PRD alerts to '
                    'ITSM.'
                ),
                "D": (
                    'Remove DEV and QAS systems from Landscape Management so SAP Cloud ALM '
                    'loses visibility into pre-production environments.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'Preventing alert fatigue in SAP Cloud ALM requires disciplined scoping: '
                'separating Production alerting from DEV/QAS dashboards, setting realistic '
                'thresholds/duration windows, deduplicating correlated events, and reserving '
                'ITSM paging exclusively for actionable Production incidents.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An SAP Cloud ALM architect wants to verify that security-relevant '
                'configurations—such as expiring X.509 certificates, insecure S/4HANA profile '
                'parameters, critical SAP security notes, and BTP trust/security baselines—do '
                'not drift out of compliance across S/4HANA Private Edition and BTP after '
                'go-live. Which SAP Cloud ALM Operations app provides continuous configuration '
                'and security compliance tracking?'
            ),
            "options": {
                "A": (
                    'Configuration & Security Analysis (CSA), collecting configuration stores '
                    'from S/4HANA and BTP to detect drift, insecure parameters, and compliance '
                    'gaps.'
                ),
                "B": (
                    'Synthetic User Monitoring (SUM), which uses headless browsers to parse '
                    'S/4HANA `RZ10` profile files every night.'
                ),
                "C": (
                    'Job & Automation Monitoring, which automatically regenerates expired '
                    '`STRUST` certificates inside S/4HANA Private Edition.'
                ),
                "D": (
                    'SAP Build Work Zone Content Explorer, which audits Fiori tile icons and '
                    'S/4HANA kernel security notes.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Configuration & Security Analysis in SAP Cloud ALM tracks configuration '
                'items, security parameters, software levels, and drift across connected '
                'S/4HANA and BTP landscapes—supporting continuous compliance audits.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A multi-tier BTP + S/4HANA Private Edition landscape experiences a complex '
                "failure: a user clicks 'Submit Fuel Order' in a BTP Fiori app -> CAP service "
                'calls Integration Suite -> Integration Suite posts an OData request through '
                'Cloud Connector into S/4HANA, where it fails with HTTP 500. How does SAP '
                'Cloud ALM correlate these hops across three different runtimes for fast '
                'root-cause isolation?'
            ),
            "options": {
                "A": (
                    'Cloud ALM restarts the CAP container, Integration Suite tenant, and '
                    'S/4HANA ICM simultaneously until HTTP 500 clears.'
                ),
                "B": (
                    'Cloud ALM requires Basis operators to manually download and merge text '
                    'traces from Linux, Cloud Foundry, and `SM21` in Excel.'
                ),
                "C": (
                    'Cloud ALM monitors only one system in isolation and drops trace context '
                    'whenever Integration Suite calls Cloud Connector.'
                ),
                "D": (
                    'Distributed correlation IDs (SAP Passport / W3C Trace Context) stitch '
                    'Fiori, CAP, Integration Suite, and S/4HANA hops together in RUM/I&EM.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'End-to-end correlation via SAP Passport / W3C Trace Context enables SAP Cloud '
                'ALM (RUM and Integration & Exception Monitoring) to link frontend clicks, BTP '
                'microservice calls, Integration Suite iFlows, and S/4HANA backend exceptions '
                'into a single traceable flow.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An oil and gas enterprise running RISE with SAP asks how SAP Cloud ALM for '
                'Operations fits alongside SAP Enterprise Cloud Services (ECS) infrastructure '
                'operations under the RISE Shared Responsibility Matrix. Which statement '
                'correctly defines the boundary?'
            ),
            "options": {
                "A": (
                    'Because RISE includes ECS, the customer has zero operational duties and '
                    'never needs to monitor interfaces, custom jobs, or BTP apps.'
                ),
                "B": (
                    'SAP ECS operates underlying IaaS/OS/DB per the RISE R&R, while '
                    'customer/AMS uses Cloud ALM for interfaces, jobs, KPIs, and BTP '
                    'workloads.'
                ),
                "C": (
                    'SAP Cloud ALM replaces SAP ECS completely, shifting hyperscaler OS '
                    "patching and HANA backups onto the customer's Basis team."
                ),
                "D": (
                    'SAP ECS automatically monitors and fixes all custom customer CAP Node.js '
                    'code and bespoke Integration Suite iFlows without customer action.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Under RISE with SAP, SAP ECS operates the underlying Private Edition '
                'technical stack (IaaS/OS/DB/managed basis per the R&R), whereas the customer '
                'and its AMS partner remain responsible for application-level '
                'operations—integrations, custom code, batch jobs, business processes, and BTP '
                'workloads—where SAP Cloud ALM is the central operational hub.'
            ),
        },
    ],
    "3.10": [
        {
            "difficulty": 'Foundation',
            "question": (
                'A Chief Information Security Officer (CISO) at a critical-infrastructure oil '
                'and gas enterprise is reviewing an SAP BTP security design document and asks: '
                "'Since SAP hosts BTP in the cloud, is SAP solely responsible for securing our "
                "BTP applications and user access?' How does the SAP BTP Shared Responsibility "
                'Model answer this?'
            ),
            "options": {
                "A": (
                    'Yes—SAP owns 100% of cloud security, including customer CAP code, BTP '
                    'Role Collection governance, and Cloud Connector allow-lists.'
                ),
                "B": (
                    'No—the customer owns 100% of security, including physical hyperscaler '
                    'data-center guards and Cloud Foundry OS kernel patching.'
                ),
                "C": (
                    'Shared security responsibilities apply only to Kubernetes clusters on '
                    'Kyma and do not cover Cloud Foundry or Integration Suite.'
                ),
                "D": (
                    'SAP secures underlying infrastructure and managed BTP services, while the '
                    'customer secures accounts, IAM/IAS, roles, Cloud Connector, custom code, '
                    'and data.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Under the SAP BTP Shared Responsibility Model, SAP secures the platform and '
                'managed infrastructure, while the customer remains accountable for identity & '
                'access management, least-privilege role collections, Cloud Connector '
                'allow-lists, secure custom coding, and data governance.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'A BTP administrator is setting up authorizations for a newly deployed custom '
                'CAP application (with `xs-security.json` defining scopes and role templates) '
                'so business users get least-privilege access. What is the exact authorization '
                'hierarchy in SAP BTP Identity and Access Management (IAM)?'
            ),
            "options": {
                "A": (
                    'End Users -> Global Account -> Cloud Connector -> Direct HANA SQL Table '
                    'Grants without intermediate role abstractions.'
                ),
                "B": (
                    'Application **Scopes** -> **Role Templates** -> **Roles** -> **Role '
                    'Collections** -> assigned to **Users** or mapped to **IAS/IdP Groups**.'
                ),
                "C": (
                    'Role Collections -> Scopes -> Classic S/4HANA PFCG Profiles -> `SU01` '
                    'dialog passwords stored inside Cloud Foundry.'
                ),
                "D": (
                    'Developers distribute raw XSUAA OAuth client secrets directly into each '
                    "business user's web browser bookmarks."
                ),
            },
            "correct": 'B',
            "explanation": (
                'SAP BTP IAM follows a clean layered model: developers define Scopes and Role '
                'Templates in `xs-security.json` (or IAS app auth), administrators bundle '
                'resulting Roles into Role Collections, and Role Collections are assigned to '
                'users—ideally dynamically via IdP/IAS group mappings.'
            ),
        },
        {
            "difficulty": 'Foundation',
            "question": (
                'During a security architecture review, a CAP developer asks how an '
                "authenticated user's permissions are verified at runtime when a browser sends "
                'an API request through the Application Router to a Cloud Foundry CAP backend '
                'service. Which cryptographic mechanism enforces this?'
            ),
            "options": {
                "A": (
                    "The browser embeds the user's plaintext Active Directory password inside "
                    'the JSON body of every OData V4 request.'
                ),
                "B": (
                    'The CAP backend trusts an unsigned `X-Role: Admin` HTTP header injected '
                    'directly by client-side SAPUI5 JavaScript.'
                ),
                "C": (
                    'The App Router fetches a signed OAuth 2.0 JWT from XSUAA/IAS carrying '
                    'user identity and scopes, which the CAP service cryptographically '
                    'validates.'
                ),
                "D": (
                    'Cloud Foundry blocks all REST requests unless the browser establishes a '
                    'stateful classic SAP GUI RFC session first.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'BTP Cloud Foundry and Kyma applications use OAuth 2.0 / OIDC JWTs signed by '
                'XSUAA or SAP Cloud Identity Services (IAS). The backend verifies the JWT '
                'cryptographic signature, issuer, expiration, and application scopes before '
                'executing any handler.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A security auditor inspecting a BTP CAP repository in Git discovers an API '
                'key and a service-account password for a third-party weather/marine API '
                'hardcoded in `default-env.json` and `srv/external.js`. What is the SAP BTP '
                'best practice for managing sensitive credentials and API secrets?'
            ),
            "options": {
                "A": (
                    'Purge secrets from Git, rotate compromised keys immediately, and move '
                    'credentials into BTP Destination Service or **SAP Credential Store**.'
                ),
                "B": (
                    'Base64-encode the API key and service password inside `srv/external.js` '
                    'so credentials appear obfuscated to anyone reading Git.'
                ),
                "C": (
                    'Relocate the plaintext API key into a public SAPUI5 frontend controller '
                    'so the browser authenticates directly without backend secrets.'
                ),
                "D": (
                    'Store the third-party API key inside a key-user Custom Field on the '
                    'S/4HANA Company Code master table.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Hardcoding credentials in Git (even Base64-encoded) is a severe security '
                'vulnerability. BTP applications should externalize endpoint auth into the BTP '
                'Destination Service and store arbitrary keys, certificates, or secrets in SAP '
                'Credential Store, rotating any leaked secret immediately.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An oil and gas enterprise operating under strict regulatory compliance '
                'requires immutable evidence of who logged into BTP Cockpit, who modified BTP '
                'Destinations or Role Collections, and which personal data records were '
                'accessed by custom BTP applications—with logs retained centrally in the '
                'corporate SIEM (Splunk / Microsoft Sentinel). Which BTP service provides this '
                'audit capability?'
            ),
            "options": {
                "A": (
                    'SAP Cloud Transport Management import queues, which record only `.mtar` '
                    'deployment statuses rather than user logins or data access.'
                ),
                "B": (
                    '**SAP Audit Log Service** (Viewer UI + Audit Log Retrieval API), '
                    'capturing platform security/config changes and custom app data-access '
                    'logs for SIEM.'
                ),
                "C": (
                    'Cloud Foundry `cf logs --recent` stdout console buffers, which '
                    'automatically archive immutable audit trails for seven years.'
                ),
                "D": (
                    'SAP Business Accelerator Hub sandbox execution logs, which store '
                    'Production BTP Cockpit configuration history.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'SAP Audit Log Service captures security events, configuration changes, and '
                'custom app data-access/modification logs securely. Because platform retention '
                'is bounded, regulated enterprises pull audit logs regularly via the Audit Log '
                'Retrieval API into their central SIEM for long-term retention.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A BTP platform administrator grants a new integration consultant the '
                '`Subaccount Administrator` role collection on the Production Integration '
                'Suite subaccount just so the consultant can monitor failed iFlows. Why does '
                'this violate BTP security fundamentals, and what is the correct approach?'
            ),
            "options": {
                "A": (
                    '`Subaccount Administrator` grants read-only access only, so it is too '
                    'restrictive for viewing failed Integration Suite iFlows.'
                ),
                "B": (
                    'SAP Integration Suite provides no granular monitoring role collections, '
                    'leaving `Subaccount Administrator` as the sole supported option.'
                ),
                "C": (
                    'Granting `Subaccount Administrator` carries zero risk because SAP Cloud '
                    'Connector blocks administrative changes from BTP Cockpit.'
                ),
                "D": (
                    '`Subaccount Administrator` grants full control over trust, destinations, '
                    'and security—violating least privilege; assign a read-only monitor role '
                    'instead.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'The principle of least privilege is foundational to BTP security: broad roles '
                'like `Subaccount Administrator` or `Global Account Administrator` should be '
                'tightly restricted and audited, while operational and support staff receive '
                'narrowly scoped task-specific role collections.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'An architect is reviewing a custom CAP backend deployed in Cloud Foundry that '
                'exposes OData V4 endpoints to an HTML5 Fiori app via the Managed Application '
                'Router. During penetration testing, the tester bypasses the App Router and '
                "sends an unauthenticated HTTP GET directly to the CAP backend's public Cloud "
                'Foundry route (`https://my-cap-srv.cfapps...`) and successfully downloads '
                'customer records! What security flaw in the CAP backend allowed this?'
            ),
            "options": {
                "A": (
                    'The CAP backend failed to enforce JWT auth/authorization (missing '
                    '`@requires`/`@restrict` or leaving `mocked` auth on), relying solely on '
                    'the App Router.'
                ),
                "B": (
                    'SAP BTP Cloud Foundry public routes do not support HTTPS TLS certificates '
                    'on custom Node.js CAP backend services.'
                ),
                "C": (
                    'SAP Cloud Connector failed to filter inbound public internet HTTP '
                    'requests targeted at the Cloud Foundry CAP route.'
                ),
                "D": (
                    'The Fiori frontend was developed in SAPUI5 rather than classic ABAP Web '
                    'Dynpro, which disables OAuth token generation.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Defense-in-depth requires every BTP backend service to independently validate '
                'OAuth 2.0 JWTs and enforce CDS `@requires`/`@restrict` authorization '
                'checks—never relying solely on the Application Router to protect direct '
                'backend routes.'
            ),
        },
        {
            "difficulty": 'Intermediate',
            "question": (
                'A security team is hardening a Production SAP BTP Cloud Foundry landscape '
                'that connects to S/4HANA Cloud Private Edition through SAP Cloud Connector. '
                'Which network and transport security combination protects data in transit '
                "from the user's browser all the way into the S/4HANA application server?"
            ),
            "options": {
                "A": (
                    'Plain HTTP from browser to BTP, TLS inside Cloud Connector, and cleartext '
                    'HTTP across the private network into S/4HANA.'
                ),
                "B": (
                    'Disabling backend TLS certificate validation in Cloud Connector so '
                    'expired or self-signed S/4HANA certificates never fail.'
                ),
                "C": (
                    'End-to-end TLS: HTTPS from browser -> BTP -> mutually authenticated TLS '
                    'Cloud Connector tunnel -> verified HTTPS (or RFC SNC) to S/4HANA.'
                ),
                "D": (
                    'Base64 payload encoding transmitted across unencrypted TCP port 8080 from '
                    'browser through BTP into S/4HANA.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'True end-to-end transport security encrypts every hop: HTTPS with strong TLS '
                'from browser to BTP, mutual-TLS reverse tunnel between BTP and Cloud '
                'Connector, and verified HTTPS (or RFC SNC) on the last mile from Cloud '
                'Connector to S/4HANA.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise architect is designing BTP security for a new SAP Build Work '
                'Zone + CAP deployment in 2026 and compares classic XSUAA-only application '
                'security against SAP Cloud Identity Services (IAS) native OIDC application '
                'authentication (`identity` service / `sap.cloud.service`). Why is SAP '
                'strategically moving BTP applications toward native IAS OIDC authentication '
                'and centralized authorization?'
            ),
            "options": {
                "A": (
                    'Native IAS OIDC removes the need for HTTPS encryption and eliminates all '
                    'authorization scope checks inside CAP services.'
                ),
                "B": (
                    'Classic XSUAA operates exclusively on deprecated SAP BTP Neo and cannot '
                    'validate OAuth 2.0 tokens inside Cloud Foundry.'
                ),
                "C": (
                    'Native IAS OIDC stores all S/4HANA financial postings inside an '
                    'unencrypted JSON directory accessible across subaccounts.'
                ),
                "D": (
                    'Native IAS OIDC streamlines cross-SAP token exchange, avoids redundant '
                    'shadow users/SAML hops, and unifies identity via SAP Global User IDs.'
                ),
            },
            "correct": 'D',
            "explanation": (
                'Native IAS OIDC integration reduces token-translation hops, unifies user '
                'identity via SAP Global User ID (`user_uuid`), simplifies cross-SAP cloud '
                "app-to-app token exchange, and aligns with SAP's modern Cloud Identity "
                'Services security architecture.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'A critical-infrastructure oil and gas client wants to ensure that even if an '
                'attacker steals a BTP Destination service key or compromises an external '
                'workstation, they cannot access the Production S/4HANA Private Edition OData '
                'APIs or the Production BTP subaccount administrative APIs from unauthorized '
                'networks. Which layered BTP security architecture mitigates credential-theft '
                'and lateral-movement risk?'
            ),
            "options": {
                "A": (
                    'Rely exclusively on complex static Basic Auth passwords while leaving BTP '
                    'Cockpit and S/4HANA endpoints open to all internet IPs.'
                ),
                "B": (
                    'Combine X.509 mTLS bindings and Principal Propagation, IAS MFA + '
                    'Conditional Access/IP controls, narrow Cloud Connector allow-lists, and '
                    'SIEM alerting.'
                ),
                "C": (
                    'Relocate Production S/4HANA destinations into a Sandbox BTP subaccount to '
                    'hide Production endpoints through obscurity.'
                ),
                "D": (
                    'Delete all BTP Destinations permanently and ask regional fuel depots to '
                    'exchange daily CSV exports over standard email.'
                ),
            },
            "correct": 'B',
            "explanation": (
                'Critical-infrastructure BTP security relies on defense-in-depth: X.509 mTLS '
                'service bindings and Principal Propagation (eliminating static secrets), MFA '
                'and IP/Conditional Access in IAS/Entra ID, tight Cloud Connector allow-lists, '
                'least-privilege IAM, and active SIEM audit monitoring.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'During an external penetration test of a CAP + SAPUI5 extension on BTP Cloud '
                'Foundry, the tester submits a forged cross-site POST request from a malicious '
                'third-party tab while an employee is logged into SAP Build Work Zone, and '
                'also tests SQL-like injection payloads in an OData `$filter` parameter. Which '
                'standard BTP/CAP security controls neutralize both attack vectors?'
            ),
            "options": {
                "A": (
                    'Disabling HTTPS session cookies in App Router and concatenating raw OData '
                    '`$filter` strings directly into native HANA `EXEC SQL`.'
                ),
                "B": (
                    'Relying strictly on client-side SAPUI5 XML view visibility checks to '
                    'prevent forged cross-site POSTs and query injection.'
                ),
                "C": (
                    'App Router CSRF protection (`X-CSRF-Token` + `SameSite` cookies) paired '
                    "with CAP's parameterized CQL/SQL execution and `@assert` input "
                    'constraints.'
                ),
                "D": (
                    'Exposing S/4HANA port 44300 directly to public browsers so requests '
                    'bypass the BTP Application Router completely.'
                ),
            },
            "correct": 'C',
            "explanation": (
                'The BTP Application Router enforces CSRF token validation and secure cookie '
                "attributes for browser sessions, while CAP's CQL query builder uses "
                'parameterized statements and CDS input constraints by default—blocking both '
                'CSRF and SQL injection when developers avoid raw string concatenation.'
            ),
        },
        {
            "difficulty": 'Advanced',
            "question": (
                'An enterprise runs multiple SAP BTP subaccounts across DEV, QAS, and PRD and '
                'wants to prevent developers from accidentally binding a DEV Cloud Foundry '
                'application to a Production SAP HANA Cloud database or routing a DEV '
                'subaccount through the Production Cloud Connector. Which combination of BTP '
                'architectural guardrails enforces hard environmental isolation?'
            ),
            "options": {
                "A": (
                    'Separate DEV/QAS and PRD subaccounts, separate PRD vs Non-Prod Cloud '
                    'Connectors, restrict PRD HANA Cloud allow-lists, and separate Test vs PRD '
                    'IAS.'
                ),
                "B": (
                    'Host DEV, QAS, and PRD inside a single subaccount and display a Cockpit '
                    'warning banner reminding developers not to touch Production.'
                ),
                "C": (
                    'Attach the DEV Cloud Connector to Production S/4HANA but rename the '
                    'virtual host to `do-not-use-prd.virtual` as a deterrent.'
                ),
                "D": (
                    'Share one universal XSUAA service key across DEV, QAS, and PRD '
                    'subaccounts so destinations resolve without per-stage configuration.'
                ),
            },
            "correct": 'A',
            "explanation": (
                'Hard blast-radius isolation across DEV/QAS and PRD requires physical and '
                'logical separation at every layer: dedicated subaccounts, separate Production '
                'HA Cloud Connector vs Non-Prod Cloud Connector, strict HANA Cloud '
                'instance-sharing/IP policies, and separated Test vs Production IAS tenants.'
            ),
        },
    ],
}
