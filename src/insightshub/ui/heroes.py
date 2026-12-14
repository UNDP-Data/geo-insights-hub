from nicegui import ui
from typing import Callable, Any,Literal
from insightshub.ui.tokens import _TextNode,  AccentColor, ACCENT_HEX
from dataclasses import dataclass
from insightshub.ui.primitives import CtaButton
from insightshub.ui.navigation import Breadcrumbs



# ---------------------------------------------------------------------------
# 7. Step 5: Hero Banners
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class HeroCardItem:
    """Data model for a card inside PageHeroCards."""

    tag: str
    title: str
    description: str
    cta_label: str = "EXPLORE"
    accent: AccentColor = "blue"
    on_click: Callable | None = None


class PageHero(ui.element):
    """UNDP Page Hero Banner supporting 'split', 'overlay', and 'minimal' layouts."""

    def __init__(
        self,
        *,
        title: str,
        subtitle: str | None = None,
        eyebrow: str | None = None,
        image_src: str | None = None,
        image_alt: str = "",
        variant: Literal["split", "overlay", "minimal"] = "split",
        cta_label: str | None = None,
        on_cta_click: Callable | None = None,
        breadcrumbs: list[tuple[str, str | None]] | None = None,
        on_breadcrumb_navigate: Callable[[str], Any] | None = None,
        accent: AccentColor | None = None,
    ) -> None:
        super().__init__(tag="section")
        effective_variant = "minimal" if (variant == "split" and not image_src) else variant
        self.classes(f"undp-page-hero undp-page-hero--{effective_variant}")
        if accent:
            self.style(f"--hero-accent: {ACCENT_HEX[accent]};")

        with self:
            if effective_variant == "overlay" and image_src:
                ui.element("img").classes("undp-page-hero__bg").props(
                    f'src="{image_src}" alt="{image_alt or title}"'
                )
                ui.element("div").classes("undp-page-hero__scrim")

            with ui.element("div").classes("undp-page-hero__content"):
                if breadcrumbs:
                    Breadcrumbs(breadcrumbs, on_navigate=on_breadcrumb_navigate)
                if eyebrow:
                    _TextNode("div", eyebrow).classes("undp-page-hero__eyebrow")
                self.title_el = _TextNode("h1", title).classes("undp-page-hero__title")
                if subtitle:
                    self.subtitle_el = _TextNode("p", subtitle).classes("undp-page-hero__subtitle")
                if cta_label:
                    with ui.row().classes("mt-2"):
                        CtaButton(cta_label, variant="primary", arrow=True, on_click=on_cta_click)

            if effective_variant == "split" and image_src:
                ui.element("img").classes("undp-page-hero__media").props(
                    f'src="{image_src}" alt="{image_alt or title}"'
                )


class PageHeroCards(ui.element):
    """UNDP Page Hero Banner paired with an overlapping bottom row of action cards."""

    def __init__(
        self,
        *,
        title: str,
        subtitle: str | None = None,
        eyebrow: str | None = None,
        image_src: str | None = None,
        cards: list[HeroCardItem | dict[str, Any]],
        accent: AccentColor = "blue",
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-hero-cards")
        self.style(f"--hero-accent: {ACCENT_HEX[accent]};")

        normalized: list[HeroCardItem] = [
            c if isinstance(c, HeroCardItem) else HeroCardItem(**c) for c in cards
        ]

        with self:
            with ui.element("div").classes("undp-hero-cards__banner"):
                if image_src:
                    ui.element("img").classes("undp-hero-cards__banner-bg").props(
                        f'src="{image_src}" alt="{title}"'
                    )
                with ui.element("div").classes("undp-hero-cards__banner-inner"):
                    if eyebrow:
                        _TextNode("div", eyebrow).classes("undp-page-hero__eyebrow").style("color: #ffffff; opacity: 0.85;")
                    _TextNode("h1", title).classes("undp-page-hero__title")
                    if subtitle:
                        _TextNode("p", subtitle).classes("undp-page-hero__subtitle").style("color: rgba(255, 255, 255, 0.88);")

            cols = max(1, min(len(normalized), 4))
            with ui.element("div").classes("undp-hero-cards__grid").style(
                f"grid-template-columns: repeat({cols}, minmax(0, 1fr));"
            ):
                for item in normalized:
                    card_el = ui.element("article").classes("undp-hero-card-item").style(
                        f"--card-accent: {ACCENT_HEX[item.accent]};"
                    )
                    with card_el:
                        with ui.element("div"):
                            _TextNode("div", item.tag).classes("undp-card-tag")
                            _TextNode("h3", item.title).style("font-size: 1.3rem; font-weight: 700; margin: 0; line-height: 1.25;")
                            _TextNode("p", item.description).classes("undp-hero-card-item__desc")
                        _TextNode("span", item.cta_label).classes("undp-cta-link")
                    if item.on_click:
                        card_el.on("click", item.on_click)


class HomePageHero(ui.element):
    """UNDP Flagship Homepage Hero with oversized display headline, lead summary,
    primary/secondary CTA actions, and full-bleed background media."""

    def __init__(
        self,
        *,
        title: str,
        lead: str,
        image_src: str,
        eyebrow: str = "UNITED NATIONS DEVELOPMENT PROGRAMME",
        primary_cta: str = "EXPLORE APPS",
        on_primary_click: Callable | None = None,
        secondary_cta: str | None = None,
        on_secondary_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-home-hero")

        with self:
            ui.element("img").classes("undp-home-hero__bg").props(f'src="{image_src}" alt="{title}"')
            ui.element("div").classes("undp-home-hero__scrim")

            with ui.element("div").classes("undp-home-hero__inner"):
                if eyebrow:
                    _TextNode("div", eyebrow).classes("undp-home-hero__tag")
                self.title_el = _TextNode("h1", title).classes("undp-home-hero__title")
                self.lead_el = _TextNode("p", lead).classes("undp-home-hero__lead")

                with ui.row().classes("gap-4 items-center flex-wrap mt-2"):
                    if primary_cta:
                        CtaButton(primary_cta, variant="primary", arrow=True, on_click=on_primary_click)
                    if secondary_cta:
                        CtaButton(secondary_cta, variant="secondary", arrow=False, on_click=on_secondary_click)