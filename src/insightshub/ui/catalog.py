from nicegui import app, ui
from insightshub.ui.tokens import UndpPage, _CSS_PATH, register_undp_assets
from insightshub.ui.primitives import (
    # Step 1: Primitives
    PageTitle,
    Heading,
    CtaButton,
    CtaLink,
    Chip,
    ProgressBar,
    Loader,
)
from insightshub.ui.cards import (
    # Step 2: Cards
    ContentCard,
    PagewideFeaturedContentCard,
    FeaturedCard,
    DownloadCard,
    BioCard,
    ImageRevealCard,
    StatsCard,
)
from insightshub.ui.forms import (
    # Step 3: Forms & Filters
    TextInput,
    TextArea,
    Checkbox,
    RadioGroup,
    CustomSelect,
    MultiSelect,
    ExpandSearch,
    FilterSearchBar,
)
from insightshub.ui.navigation import (
    # Step 4: Navigation & Page Chrome
    CountrySiteHeader,
    GlobalHeader,
    Breadcrumbs,
    Pagination,
    LanguageSwitcher,
    Sidebar,
    Footer,
    UndpTabs,
)
from insightshub.ui.heroes import (
    # Step 5: Hero Banners
    HeroCardItem,
    PageHero,
    PageHeroCards,
    HomePageHero,
)
from insightshub.ui.editorial import (
    # Step 6: Disclosure, Overlays and Editorial
    DownloadAsset,
    StatItem,
    Accordion,
    Modal,
    DownloadModal,
    Stats,
    AuthorSummary,
    Blockquote,
    UndpTable,
    Alert,
)
from insightshub.ui.galleries import (
    # Step 7: Carousels and Galleries
    CarouselSlide,
    GalleryImage,
    ExpertiseItem,
    FixedSizeCarousel,
    FluidImageSizeCarousel,
    ImageOnlyCarousel,
    StatsSlider,
    LightboxGallery,
    ParallaxGallery,
    OurExpertise,
)


@ui.page("/")
def preview() -> None:
    with UndpPage(accent="blue"):
        PageTitle(
            "UNDP Design System for NiceGUI",
            subtitle="Native reactive Python components styled with official UNDP tokens",
        )

        tabs = UndpTabs(on_change=lambda e: ui.notify(f"Switched to: {e.value}"))

        # -------------------------------------------------------------------
        # TAB 1: Step 1 Primitives
        # -------------------------------------------------------------------
        with tabs.add_tab("1. Primitives", active=True):
            with ui.column().classes("w-full gap-8"):
                with ui.column().classes("gap-2"):
                    Heading("Display Heading", level=2, big=True)
                    Heading("Section Heading (H3)", level=3)
                    ui.label("Body copy rendered in ProximaNova with clean typographic contrast.")

                with ui.row().classes("gap-4 items-center flex-wrap"):
                    CtaButton("Primary Action", variant="primary", on_click=lambda: ui.notify("Primary!"))
                    CtaButton("Secondary Action", variant="secondary", arrow=False, on_click=lambda: ui.notify("Secondary!"))
                    CtaLink("Read Methodology", on_click=lambda: ui.notify("Link clicked"))

                with ui.row().classes("gap-2 items-center flex-wrap"):
                    Chip("Climate Resilience", on_click=lambda: ui.notify("Chip: Climate"))
                    Chip("Crisis Response")
                    Chip("Geospatial AI")

                with ui.column().classes("w-full max-w-md gap-3"):
                    bar = ProgressBar(40)
                    with ui.row().classes("gap-3 items-center"):
                        CtaButton("Advance to 85%", small=True, arrow=False, on_click=lambda: bar.set_value(85))
                        Loader()

        # -------------------------------------------------------------------
        # TAB 2: Step 2 Cards
        # -------------------------------------------------------------------
        with tabs.add_tab("2. Cards"):
            with ui.column().classes("w-full gap-8"):
                PagewideFeaturedContentCard(
                    tag="CRISIS RESPONSE",
                    title="RAPIDA Rapid Post-Disaster Exposure Assessment",
                    description="Generate rapid exposure statistics and one-page briefs across flood and earthquake footprints.",
                    image_src="https://picsum.photos/seed/undp-wide/900/560",
                    cta_label="LAUNCH APP",
                    on_click=lambda: ui.notify("Launched RAPIDA"),
                )

                with ui.grid(columns=3).classes("w-full gap-6"):
                    ContentCard(
                        tag="CLIMATE MODELING",
                        title="Subnational Heat Stress Projections",
                        description="High-resolution climate hazard layers for agricultural planning.",
                        image_src="https://picsum.photos/seed/undp-c1/640/400",
                        on_click=lambda: ui.notify("Climate card"),
                    )
                    ContentCard(
                        tag="GENDER & CARE",
                        title="Geo CareAtlas: Care Infrastructure",
                        description="Spatial accessibility indicators combining facility locations and travel times.",
                        accent="green",
                        on_click=lambda: ui.notify("CareAtlas card"),
                    )
                    ContentCard(
                        tag="POLICY BRIEF",
                        title="Financing Sovereign Resilience",
                        description="Diagnostic evidence on fiscal space and domestic resource mobilization.",
                        accent="red",
                        on_click=lambda: ui.notify("Policy card"),
                    )

                FeaturedCard(
                    tag="FLAGSHIP INITIATIVE",
                    title="Data Futures Exchange: Open Intelligence for Development",
                    description="Connecting global datasets, reproducible notebooks, and national policy teams.",
                    image_src="https://picsum.photos/seed/undp-feat/800/500",
                    on_click=lambda: ui.notify("Featured card"),
                )

                with ui.grid(columns=3).classes("w-full gap-6"):
                    DownloadCard(
                        title="Human Development Report 2025 — Technical Annex",
                        file_format="PDF",
                        file_size="4.8 MB",
                        image_src="https://picsum.photos/seed/undp-dl1/480/360",
                        on_click=lambda: ui.notify("Downloading PDF..."),
                    )
                    ImageRevealCard(
                        tag="ENERGY ACCESS",
                        title="Solar Micro-Grids for Rural Clinics",
                        description="Geospatial electrification modeling across 14 countries.",
                        image_src="https://picsum.photos/seed/undp-rev1/720/450",
                        on_click=lambda: ui.notify("Reveal card"),
                    )
                    StatsCard(
                        value="170+",
                        title="Countries & Territories",
                        description="Supported through country-owned digital and policy portfolios.",
                        accent="blue",
                    )

                with ui.grid(columns=4).classes("w-full gap-6"):
                    for idx, (person, role) in enumerate([
                        ("Dr. Amara Okafor", "Lead Geospatial Scientist"),
                        ("Mateo Silva", "Crisis Recovery Specialist"),
                        ("Elena Lindqvist", "Climate Finance Advisor"),
                        ("Kenji Takahashi", "Cloud Systems Architect"),
                    ], start=1):
                        BioCard(
                            name=person,
                            role=role,
                            image_src=f"https://picsum.photos/seed/undp-bio{idx}/400/500",
                            on_click=lambda p=person: ui.notify(f"Profile: {p}"),
                        )

        # -------------------------------------------------------------------
        # TAB 3: Step 3 Forms & Filters
        # -------------------------------------------------------------------
        with tabs.add_tab("3. Forms"):
            with ui.column().classes("w-full gap-8"):

                # 1. Composite Filter & Search Bar
                with ui.column().classes("w-full gap-3"):
                    Heading("1. Filter & Search Bar (FilterSearchBar)", level=3)
                    filter_status = ui.label("Active query: none").classes("text-sm text-[#55606e]")
                    FilterSearchBar(
                        facets={
                            "THEMATIC AREA": ["Climate", "Crisis Recovery", "Poverty", "Energy", "Biodiversity"],
                            "REGION": ["Global", "Africa", "Asia-Pacific", "LAC", "Arab States"],
                            "ASSET TYPE": ["Interactive App", "Notebook", "Dataset", "Policy Brief"],
                        },
                        on_filter=lambda state: filter_status.set_text(f"Active filter state: {state}"),
                    )

                # 2. Selects & Standalone Search
                with ui.column().classes("w-full gap-3"):
                    Heading("2. Dropdowns & Search (CustomSelect, MultiSelect, ExpandSearch)", level=3)
                    with ui.grid(columns=3).classes("w-full gap-6"):
                        CustomSelect(
                            "COUNTRY / TERRITORY",
                            ["Global", "Kenya", "Indonesia", "Colombia", "Nepal"],
                            value="Global",
                            clearable=True,
                            on_change=lambda e: ui.notify(f"Country: {e.value}"),
                        )
                        MultiSelect(
                            "SDG GOALS",
                            ["SDG 1: No Poverty", "SDG 7: Clean Energy", "SDG 13: Climate Action", "SDG 15: Life on Land"],
                            value=["SDG 13: Climate Action"],
                            on_change=lambda e: ui.notify(f"SDGs: {e.value}"),
                        )
                        with ui.element("div").classes("undp-field-group"):
                            ui.element("label").classes("undp-field-label").props('textContent="STANDALONE SEARCH"')
                            ExpandSearch(on_search=lambda q: ui.notify(f"Search: {q}") if q else None)

                # 3. Text Inputs, Checkboxes & Radio Controls
                with ui.column().classes("w-full gap-3"):
                    Heading("3. Inputs & Selection Controls (TextInput, TextArea, Checkbox, RadioGroup)", level=3)
                    with ui.grid(columns=2).classes("w-full gap-6"):
                        name_field = TextInput(
                            "NOTEBOOK TITLE",
                            placeholder="e.g. Flood Exposure Assessment",
                            hint="Used as the card headline in Insights Hub.",
                        )
                        RadioGroup(
                            "VISIBILITY",
                            ["Public", "Internal UNDP", "Draft"],
                            value="Public",
                        )

                    summary_field = TextArea(
                        "EXECUTIVE SUMMARY",
                        placeholder="Describe methodology, data sources, and policy relevance...",
                        rows=3,
                    )

                    with ui.row().classes("gap-6 items-center"):
                        cb_public = Checkbox("Enable unauthenticated public launch", value=True)
                        cb_gpu = Checkbox("Request GPU compute profile", value=False, accent="red")

                    CtaButton(
                        "Inspect Form Values",
                        variant="primary",
                        on_click=lambda: ui.notify(
                            f"Title='{name_field.value}', Public={cb_public.value}, GPU={cb_gpu.value}"
                        ),
                    )

        # -------------------------------------------------------------------
        # TAB 4: Step 4 Navigation & Page Chrome
        # -------------------------------------------------------------------
        with tabs.add_tab("4. Navigation"):
            with ui.column().classes("w-full gap-10"):
                # 1. Country / Platform Site Header (with live auth resize test)
                with ui.column().classes("w-full gap-3"):
                    Heading("1. CountrySiteHeader (Locked Left Nav + Dynamic Actions)", level=3)
                    site_header = CountrySiteHeader(
                        region="Digital, AI & Innovation",
                        title="Insights Hub",
                        nav_items=[
                            ("Home", "/"),
                            ("Apps", "/apps"),
                            ("Datasets", "/datasets"),
                            ("Docs", "/docs"),
                        ],
                        current_path="/apps",
                        on_navigate=lambda p: ui.notify(f"Navigated to {p}"),
                    )

                    auth_state = {"logged_in": False}

                    def render_header_actions() -> None:
                        site_header.actions.clear()
                        with site_header.actions:
                            LanguageSwitcher(
                                value="en",
                                on_change=lambda lang: ui.notify(f"Language switched to: {lang}"),
                            )
                            if auth_state["logged_in"]:
                                ui.button(icon="dns", on_click=lambda: ui.notify("Sessions")).props(
                                    "flat round dense color=secondary"
                                )
                                ui.button(icon="tune", on_click=lambda: ui.notify("Settings")).props(
                                    "flat round dense color=secondary"
                                )
                            ui.button(
                                icon="account_circle",
                                on_click=lambda: (
                                    auth_state.update(logged_in=not auth_state["logged_in"]),
                                    render_header_actions(),
                                    ui.notify("Toggled login state — notice nav items stayed fixed!"),
                                ),
                            ).props(
                                f'flat round dense color="{"primary" if auth_state["logged_in"] else "secondary"}"'
                            )

                    render_header_actions()

                # 2. Global Header
                with ui.column().classes("w-full gap-3"):
                    Heading("2. GlobalHeader", level=3)
                    g_header = GlobalHeader(
                        nav_items=[("Who We Are", "/who"), ("What We Do", "/what"), ("Our Impact", "/impact")],
                        on_navigate=lambda p: ui.notify(f"Global nav: {p}"),
                    )
                    with g_header.actions:
                        LanguageSwitcher(value="en")

                # 3. Breadcrumbs & Pagination
                with ui.column().classes("w-full gap-3"):
                    Heading("3. Breadcrumbs & Pagination", level=3)
                    Breadcrumbs(
                        [
                            ("Home", "/"),
                            ("Apps", "/apps"),
                            ("Crisis Response", "/apps/crisis"),
                            ("RAPIDA One-Pager", None),
                        ],
                        on_navigate=lambda href: ui.notify(f"Breadcrumb -> {href}"),
                    )
                    page_readout = ui.label("Current page: 1 of 12").classes("text-sm text-[#55606e]")
                    Pagination(
                        total_pages=12,
                        page=1,
                        on_change=lambda p: page_readout.set_text(f"Current page: {p} of 12"),
                    )

                # 4. Sidebar Navigation
                with ui.column().classes("w-full gap-3"):
                    Heading("4. Sidebar Navigation", level=3)
                    with ui.grid(columns="280px 1fr").classes("w-full gap-6 items-start"):
                        Sidebar(
                            {
                                "EXPLORE": [
                                    ("Platform Overview", "overview"),
                                    ("Geospatial Notebooks", "geospatial"),
                                    ("Climate & Agriculture", "climate"),
                                ],
                                "ADMINISTRATION": [
                                    ("Active Compute Sessions", "sessions"),
                                    ("Repository Sync", "sync"),
                                ],
                            },
                            active_key="overview",
                            on_select=lambda key: sidebar_detail.set_text(f"Selected section: {key}"),
                        )
                        sidebar_detail = ui.label("Selected section: overview").classes(
                            "p-6 bg-[#f7f7f7] border-t-2 border-black w-full"
                        )

                # 5. Footers (Standard Blue & Compact Black)
                with ui.column().classes("w-full gap-4"):
                    Heading("5. Footer (Standard Blue & Compact Variant)", level=3)
                    Footer(
                        brand_lines=("United Nations", "Development Programme"),
                        social_links=[("GitHub", "https://github.com/UNDP-Data"), ("X", "https://x.com/UNDP")],
                        variant="blue",
                    )
                    Footer(
                        brand_lines=("United Nations", "Development Programme"),
                        variant="black",
                        compact=True,
                    )

        # -------------------------------------------------------------------
        # TAB 5: Step 5 Hero Banners
        # -------------------------------------------------------------------
        with tabs.add_tab("5. Heroes"):
            with ui.column().classes("w-full gap-12"):
                # 1. Homepage Hero
                with ui.column().classes("w-full gap-3"):
                    Heading("1. HomePageHero (Flagship Full-Bleed Landing Hero)", level=3)
                    HomePageHero(
                        eyebrow="DIGITAL, AI & INNOVATION · INSIGHTS HUB",
                        title="Data Into Sustainable Development Action",
                        lead=(
                            "Explore interactive spatial apps and reproducible Python notebooks spanning "
                            "crisis response, climate resilience, and subnational poverty."
                        ),
                        image_src="https://picsum.photos/seed/undp-homehero/1400/700",
                        primary_cta="BROWSE APPLICATIONS",
                        on_primary_click=lambda: ui.notify("Scrolling to applications..."),
                        secondary_cta="DOCUMENTATION",
                        on_secondary_click=lambda: ui.notify("Opening documentation..."),
                    )

                # 2. PageHero (Split & Overlay Variants)
                with ui.column().classes("w-full gap-4"):
                    Heading("2. PageHero (Split & Overlay Variants)", level=3)
                    PageHero(
                        eyebrow="CRISIS RESPONSE & RECOVERY",
                        title="RAPIDA Rapid Exposure Assessment",
                        subtitle="Generate standardized post-disaster population, infrastructure, and agriculture exposure briefs in minutes.",
                        image_src="https://picsum.photos/seed/undp-split/900/560",
                        variant="split",
                        cta_label="LAUNCH WORKSPACE",
                        on_cta_click=lambda: ui.notify("Launching RAPIDA..."),
                        breadcrumbs=[("Home", "/"), ("Apps", "/apps"), ("RAPIDA", None)],
                        accent="blue",
                    )

                    PageHero(
                        eyebrow="CLIMATE & NATURE",
                        title="Essential Life Support Areas (ELSA)",
                        subtitle="Spatial planning intelligence helping countries align biodiversity, climate, and sustainable development targets.",
                        image_src="https://picsum.photos/seed/undp-overlay/1200/520",
                        variant="overlay",
                        cta_label="EXPLORE ATLAS",
                        on_cta_click=lambda: ui.notify("Exploring ELSA Atlas..."),
                        accent="green",
                    )

                # 3. PageHeroCards (Hero + Overlapping Feature Cards)
                with ui.column().classes("w-full gap-3"):
                    Heading("3. PageHeroCards (Hero Header + Overlapping Action Cards)", level=3)
                    PageHeroCards(
                        eyebrow="THEMATIC PORTFOLIOS",
                        title="Explore Analytical Workspaces",
                        subtitle="Select a domain below to launch live data applications or inspect reproducible notebooks.",
                        image_src="https://picsum.photos/seed/undp-herocards/1400/500",
                        accent="blue",
                        cards=[
                            HeroCardItem(
                                tag="PORTFOLIO 01",
                                title="Crisis & Early Recovery",
                                description="Rapid flood and earthquake exposure modeling using OCHA COD-AB and GDACS feeds.",
                                cta_label="OPEN PORTFOLIO",
                                accent="red",
                                on_click=lambda: ui.notify("Selected Crisis & Early Recovery"),
                            ),
                            HeroCardItem(
                                tag="PORTFOLIO 02",
                                title="Climate & Energy Access",
                                description="Subnational heat-stress projections and solar micro-grid electrification planning.",
                                cta_label="OPEN PORTFOLIO",
                                accent="green",
                                on_click=lambda: ui.notify("Selected Climate & Energy Access"),
                            ),
                            HeroCardItem(
                                tag="PORTFOLIO 03",
                                title="Gender & Care Economy",
                                description="Geo CareAtlas spatial accessibility indicators for care facilities and demographics.",
                                cta_label="OPEN PORTFOLIO",
                                accent="blue",
                                on_click=lambda: ui.notify("Selected Gender & Care Economy"),
                            ),
                        ],
                    )

        # -------------------------------------------------------------------
        # TAB 6: Step 6 Disclosure, Overlays & Editorial
        # -------------------------------------------------------------------
        with tabs.add_tab("6. Overlays"):
            with ui.column().classes("w-full gap-10"):
                # 1. Alerts (Info, Success, Warning, Error)
                with ui.column().classes("w-full gap-3"):
                    Heading("1. Alert Banners (Info, Warning & Access Restricted)", level=3)
                    Alert(
                        eyebrow="SYSTEM NOTICE",
                        title="Isolated Ephemeral Compute Ready",
                        message="Notebooks run in dedicated Kubernetes workspaces with automatic Git branch synchronization.",
                        variant="info",
                        dismissible=True,
                    )
                    Alert(
                        eyebrow="ACCESS RESTRICTED",
                        title="Authentication Required",
                        message="Private repositories cannot be accessed without GitHub sign-in. Please authenticate to launch an editor session.",
                        variant="error",
                        cta_label="SIGN IN WITH GITHUB",
                        on_cta_click=lambda: ui.notify("Redirecting to GitHub OAuth..."),
                    )

                # 2. Stats Strip
                with ui.column().classes("w-full gap-3"):
                    Heading("2. Stats Strip (Multi-Column KPI Band)", level=3)
                    stats_band = Stats([
                        StatItem(
                            "170+",
                            "Countries & Territories",
                            "Delivering country-owned digital and policy solutions.",
                            accent="blue",
                        ),
                        StatItem(
                            "48",
                            "Analytical Notebooks",
                            "Reproducible Python modules spanning climate, poverty, and crisis.",
                            accent="green",
                        ),
                        StatItem(
                            "< 90s",
                            "Workspace Provisioning",
                            "On-demand cloud execution with zero local setup.",
                            accent="red",
                        ),
                    ])
                    with ui.row():
                        CtaButton(
                            "Simulate Live Metric Update",
                            variant="secondary",
                            small=True,
                            arrow=False,
                            on_click=lambda: stats_band.set_value(1, "52"),
                        )

                # 3. Accordion (Single- & Multi-Expand + Nested Interactive Controls)
                with ui.column().classes("w-full gap-3"):
                    Heading("3. Accordion (With Nested Interactive NiceGUI Content)", level=3)
                    acc = Accordion(multi_expand=False)
                    acc.add_item(
                        "How does on-demand notebook execution work?",
                        "Each session spawns an isolated container with sparse Git checkout, ensuring fast startup and reproducible dependencies.",
                        expanded=True,
                    )
                    acc.add_item(
                        "What geospatial and socioeconomic datasets are pre-configured?",
                        "OCHA COD-AB administrative boundaries, GDACS live hazard alerts, WorldPop demographics, and subnational climate projections.",
                    )
                    with acc.add_item("Interactive Workspace Controls"):
                        with ui.row().classes("items-center gap-4 pt-2"):
                            CtaButton(
                                "Pull Latest Git Changes",
                                small=True,
                                on_click=lambda: ui.notify("Repository synced!"),
                            )
                            Chip("Branch: main")

                # 4. Modals & DownloadModal
                with ui.column().classes("w-full gap-3"):
                    Heading("4. Modal & DownloadModal", level=3)
                    info_modal = Modal(
                        "Launch Ephemeral Workspace",
                        eyebrow="COMPUTE PROFILE",
                        accent="blue",
                    )
                    with info_modal.body:
                        ui.label("Select compute resources for your Marimo editing session:")
                        RadioGroup(
                            "CPU / MEMORY TIER",
                            ["Standard (2 vCPU · 4 GB)", "High-Memory (4 vCPU · 16 GB)"],
                            value="Standard (2 vCPU · 4 GB)",
                            inline=False,
                        )
                    with info_modal.footer:
                        CtaButton(
                            "CANCEL",
                            variant="secondary",
                            small=True,
                            arrow=False,
                            on_click=info_modal.close,
                        )
                        CtaButton(
                            "START POD",
                            variant="primary",
                            small=True,
                            on_click=lambda: (info_modal.close(), ui.notify("Spawning session...")),
                        )

                    dl_modal = DownloadModal(
                        "RAPIDA Post-Disaster Exposure Package",
                        description="Download the standardized situation brief and spatial exposure layers generated for the current event.",
                        assets=[
                            DownloadAsset(
                                "Executive One-Pager Brief",
                                "PDF",
                                "2.4 MB",
                                on_download=lambda: ui.notify("Downloading PDF..."),
                            ),
                            DownloadAsset(
                                "Admin-2 Exposure Statistics",
                                "CSV",
                                "410 KB",
                                on_download=lambda: ui.notify("Downloading CSV..."),
                            ),
                            DownloadAsset(
                                "Vector Hazard & Exposure Layers",
                                "GPKG",
                                "14.8 MB",
                                on_download=lambda: ui.notify("Downloading GPKG..."),
                            ),
                        ],
                    )

                    with ui.row().classes("gap-4"):
                        CtaButton(
                            "Open Configuration Modal",
                            variant="secondary",
                            arrow=False,
                            on_click=info_modal.open,
                        )
                        CtaButton(
                            "Open Download Modal",
                            variant="primary",
                            arrow=True,
                            on_click=dl_modal.open,
                        )

                # 5. Editorial: AuthorSummary & Blockquote
                with ui.column().classes("w-full gap-4"):
                    Heading("5. Editorial (AuthorSummary & Blockquote)", level=3)
                    AuthorSummary(
                        name="Dr. Amara Okafor",
                        role="Lead Geospatial Data Scientist · Digital, AI & Innovation",
                        avatar_src="https://picsum.photos/seed/undp-author/160/160",
                        published_date="PUBLISHED DECEMBER 2026 · 6 MIN READ",
                        bio="Leads open-source spatial modeling and rapid post-disaster exposure workflows supporting UNDP Country Offices.",
                    )
                    Blockquote(
                        "When analytical models are packaged as open, reproducible applications rather than static PDFs, country teams can test policy trade-offs in real time.",
                        author="Digital, AI & Innovation Team",
                        role="United Nations Development Programme",
                        accent="blue",
                    )

                # 6. UNDP Data Table
                with ui.column().classes("w-full gap-3"):
                    Heading("6. UndpTable (Sortable Institutional Data Table)", level=3)
                    UndpTable(
                        columns=[
                            ("notebook", "Application / Notebook"),
                            ("domain", "Thematic Domain"),
                            ("region", "Coverage"),
                            ("status", "Status"),
                        ],
                        rows=[
                            {
                                "id": 1,
                                "notebook": "RAPIDA One-Pager",
                                "domain": "Crisis Response",
                                "region": "Global",
                                "status": "Published",
                            },
                            {
                                "id": 2,
                                "notebook": "Geo CareAtlas",
                                "domain": "Gender & Care",
                                "region": "Africa / LAC",
                                "status": "Published",
                            },
                            {
                                "id": 3,
                                "notebook": "Crop Yield & Heat Stress",
                                "domain": "Climate Modeling",
                                "region": "Asia-Pacific",
                                "status": "Published",
                            },
                            {
                                "id": 4,
                                "notebook": "Subnational MPI Explorer",
                                "domain": "Poverty & Inequality",
                                "region": "Global",
                                "status": "Beta",
                            },
                        ],
                        on_row_click=lambda row: ui.notify(f"Selected row: {row['notebook']}"),
                    )

        # -------------------------------------------------------------------
        # TAB 7: Step 7 Carousels & Galleries
        # -------------------------------------------------------------------
        with tabs.add_tab("7. Carousels"):
            with ui.column().classes("w-full gap-12"):
                # 1. Our Expertise Interactive Showcase
                with ui.column().classes("w-full gap-3"):
                    Heading("1. OurExpertise (Interactive Thematic Pillar Explorer)", level=3)
                    OurExpertise([
                        ExpertiseItem(
                            eyebrow="PILLAR 01 · CRISIS RESPONSE",
                            title="Early Recovery & Disaster Exposure",
                            description="Rapidly quantify affected populations, health facilities, and road networks within hours of flood or seismic events.",
                            image_src="https://picsum.photos/seed/undp-exp1/1000/650",
                            accent="red",
                            on_click=lambda: ui.notify("Opened Crisis Response portfolio"),
                        ),
                        ExpertiseItem(
                            eyebrow="PILLAR 02 · CLIMATE & NATURE",
                            title="Climate Resilience & Essential Ecosystems",
                            description="Combine subnational crop yield projections with spatial conservation planning to guide national adaptation plans.",
                            image_src="https://picsum.photos/seed/undp-exp2/1000/650",
                            accent="green",
                            on_click=lambda: ui.notify("Opened Climate & Nature portfolio"),
                        ),
                        ExpertiseItem(
                            eyebrow="PILLAR 03 · DIGITAL PUBLIC GOODS",
                            title="Open Data & Reproducible Notebooks",
                            description="Equip country offices with browser-based Python analytical modules backed by on-demand cloud compute.",
                            image_src="https://picsum.photos/seed/undp-exp3/1000/650",
                            accent="blue",
                            on_click=lambda: ui.notify("Opened Digital Public Goods portfolio"),
                        ),
                    ])

                # 2. FixedSizeCarousel
                FixedSizeCarousel(
                    heading="2. FixedSizeCarousel (Uniform Card Slider)",
                    slides=[
                        CarouselSlide(
                            tag="APP",
                            title="RAPIDA One-Pager",
                            description="Automated post-disaster exposure briefs with PDF and GeoPackage export.",
                            image_src="https://picsum.photos/seed/undp-fs1/640/400",
                            accent="red",
                            on_click=lambda: ui.notify("Slide 1: RAPIDA"),
                        ),
                        CarouselSlide(
                            tag="NOTEBOOK",
                            title="Geo CareAtlas",
                            description="Subnational accessibility to childcare and eldercare infrastructure.",
                            image_src="https://picsum.photos/seed/undp-fs2/640/400",
                            accent="blue",
                            on_click=lambda: ui.notify("Slide 2: CareAtlas"),
                        ),
                        CarouselSlide(
                            tag="MODEL",
                            title="Agricultural Heat Stress",
                            description="District-level climate yield sensitivity across staple crops.",
                            image_src="https://picsum.photos/seed/undp-fs3/640/400",
                            accent="green",
                            on_click=lambda: ui.notify("Slide 3: Heat Stress"),
                        ),
                        CarouselSlide(
                            tag="INDEX",
                            title="Subnational MPI Explorer",
                            description="Multidimensional poverty disaggregation across 1,200+ regions.",
                            image_src="https://picsum.photos/seed/undp-fs4/640/400",
                            accent="yellow",
                            on_click=lambda: ui.notify("Slide 4: MPI Explorer"),
                        ),
                    ],
                )

                # 3. StatsSlider
                StatsSlider(
                    heading="3. StatsSlider (Horizontal KPI Slider)",
                    items=[
                        StatItem(
                            "170+",
                            "Countries & Territories",
                            "Active country office deployments.",
                            accent="blue",
                        ),
                        StatItem(
                            "48",
                            "Published Modules",
                            "Peer-reviewed analytical notebooks.",
                            accent="green",
                        ),
                        StatItem(
                            "12M",
                            "Hectares Mapped",
                            "Essential life support areas prioritized.",
                            accent="red",
                        ),
                        StatItem(
                            "99.9%",
                            "Reproducible Runs",
                            "Version-controlled Git + container environments.",
                            accent="yellow",
                        ),
                    ],
                )

                # 4. ImageOnlyCarousel
                with ui.column().classes("w-full gap-3"):
                    Heading("4. ImageOnlyCarousel (Full-Width Media Viewer)", level=3)
                    ImageOnlyCarousel([
                        GalleryImage(
                            image_src="https://picsum.photos/seed/undp-imgc1/1400/600",
                            caption="Field verification of flood-affected agricultural corridors in South Asia.",
                            credit="Photo: UNDP Country Office",
                        ),
                        GalleryImage(
                            image_src="https://picsum.photos/seed/undp-imgc2/1400/600",
                            caption="Community solar mini-grid installation powering rural health clinics.",
                            credit="Photo: UNDP Energy Hub",
                        ),
                        GalleryImage(
                            image_src="https://picsum.photos/seed/undp-imgc3/1400/600",
                            caption="Participatory spatial planning workshop with national statistical agencies.",
                            credit="Photo: UNDP Digital & AI",
                        ),
                    ])

                # 5. FluidImageSizeCarousel
                FluidImageSizeCarousel(
                    heading="5. FluidImageSizeCarousel (Mixed Aspect Ratios)",
                    slides=[
                        CarouselSlide(
                            title="Landscape Satellite Mosaic",
                            description="Sentinel-2 surface water extent composite.",
                            image_src="https://picsum.photos/seed/undp-fl1/900/540",
                        ),
                        CarouselSlide(
                            title="Portrait Field Brief",
                            description="Vertical mobile-first situation card.",
                            image_src="https://picsum.photos/seed/undp-fl2/420/640",
                        ),
                        CarouselSlide(
                            title="Square Regional Tile",
                            description="Admin-2 gridded population density layer.",
                            image_src="https://picsum.photos/seed/undp-fl3/600/600",
                        ),
                    ],
                )

                # 6. LightboxGallery
                with ui.column().classes("w-full gap-3"):
                    Heading("6. LightboxGallery (Click Any Image for Full-Screen Lightbox)", level=3)
                    LightboxGallery([
                        GalleryImage(
                            image_src="https://picsum.photos/seed/undp-lb1/1100/800",
                            caption="Coastal resilience mangrove restoration mapping.",
                            credit="UNDP Climate & Forests",
                            tag="CLIMATE",
                        ),
                        GalleryImage(
                            image_src="https://picsum.photos/seed/undp-lb2/1100/800",
                            caption="Post-earthquake infrastructure damage assessment.",
                            credit="UNDP Crisis Bureau",
                            tag="CRISIS",
                        ),
                        GalleryImage(
                            image_src="https://picsum.photos/seed/undp-lb3/1100/800",
                            caption="Urban heat island telemetry and green corridor planning.",
                            credit="UNDP Urban Lab",
                            tag="URBAN",
                        ),
                    ])

                # 7. ParallaxGallery
                with ui.column().classes("w-full gap-3"):
                    Heading("7. ParallaxGallery (Sticky Narrative + Staggered Visual Plates)", level=3)
                    ParallaxGallery(
                        eyebrow="VISUAL STORYTELLING",
                        title="From Raw Earth Observation to National Policy Decisions",
                        description=(
                            "As you scroll through the visual plates on the right, the narrative column stays "
                            "anchored—mirroring UNDP's long-form editorial report layouts."
                        ),
                        cta_label="READ FULL REPORT",
                        on_cta_click=lambda: ui.notify("Opening full visual report..."),
                        plates=[
                            GalleryImage(
                                image_src="https://picsum.photos/seed/undp-px1/960/600",
                                caption="01 · Automated Hazard Ingestion & Boundary Alignment",
                                credit="OCHA COD-AB + GDACS live feeds",
                            ),
                            GalleryImage(
                                image_src="https://picsum.photos/seed/undp-px2/960/600",
                                caption="02 · Subnational Demographic & Infrastructure Overlay",
                                credit="WorldPop + OpenStreetMap critical facilities",
                            ),
                            GalleryImage(
                                image_src="https://picsum.photos/seed/undp-px3/960/600",
                                caption="03 · Publication-Ready Situation Briefs & Open GeoPackages",
                                credit="Exported directly from Insights Hub",
                            ),
                        ],
                    )


if __name__ in {"__main__", "__mp_main__"}:
    app.add_static_files("/static", _CSS_PATH.parent)
    register_undp_assets()
    ui.run(title="UNDP Components Showcase", reload=True, show=False)