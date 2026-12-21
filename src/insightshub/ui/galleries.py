from nicegui import ui
from typing import Callable, Any,Literal
from insightshub.ui.tokens import _TextNode,  AccentColor, ACCENT_HEX
from dataclasses import dataclass
from insightshub.ui.primitives import CtaButton
from insightshub.ui.primitives import Heading,ProgressBar
from insightshub.ui.editorial import StatItem
from uuid import uuid4

# ---------------------------------------------------------------------------
# 9. Step 7: Carousels & Galleries
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class CarouselSlide:
    """Data model for a slide in FixedSizeCarousel or FluidImageSizeCarousel."""

    title: str
    image_src: str
    tag: str | None = None
    description: str | None = None
    cta_label: str = "READ MORE"
    accent: AccentColor = "blue"
    on_click: Callable | None = None


@dataclass(frozen=True)
class GalleryImage:
    """Data model for ImageOnlyCarousel, LightboxGallery, and ParallaxGallery."""

    image_src: str
    caption: str
    credit: str | None = None
    tag: str | None = None


@dataclass(frozen=True)
class ExpertiseItem:
    """Data model for a thematic domain inside OurExpertise."""

    title: str
    eyebrow: str
    description: str
    image_src: str
    cta_label: str = "EXPLORE PORTFOLIO"
    accent: AccentColor = "blue"
    on_click: Callable | None = None


class FixedSizeCarousel(ui.element):
    """UNDP Fixed-Size Horizontal Card Carousel with scroll-snap, counter, and progress bar."""

    def __init__(
        self,
        slides: list[CarouselSlide],
        *,
        heading: str | None = None,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-carousel")
        self._slides = slides
        self._index = 0
        self._track_id = f"undp-fixed-track-{uuid4().hex[:8]}"

        with self:
            with ui.element("div").classes("undp-carousel__header"):
                if heading:
                    Heading(heading, level=3)
                else:
                    ui.element("div")

                with ui.row().classes("items-center gap-4"):
                    self._counter = _TextNode(
                        "span", f"01 / {len(self._slides):02d}" if self._slides else "00 / 00"
                    ).style("font-size: 0.8125rem; font-weight: 700; letter-spacing: 0.08em;")
                    with ui.element("div").classes("undp-carousel__controls"):
                        prev_btn = _TextNode("button", "‹").classes("undp-carousel__arrow").props('type="button" aria-label="Previous slide"')
                        next_btn = _TextNode("button", "›").classes("undp-carousel__arrow").props('type="button" aria-label="Next slide"')
                        prev_btn.on("click", lambda: self.step(-1))
                        next_btn.on("click", lambda: self.step(1))

            with ui.element("div").classes("undp-carousel__track").props(f'id="{self._track_id}"'):
                for slide in self._slides:
                    card = ui.element("article").classes("undp-carousel__fixed-slide").style(
                        f"--slide-accent: {ACCENT_HEX[slide.accent]};"
                    )
                    with card:
                        with ui.element("div"):
                            if slide.tag:
                                _TextNode("div", slide.tag).classes("undp-card-tag")
                            ui.element("img").classes("undp-carousel__slide-img").props(
                                f'src="{slide.image_src}" alt="{slide.title}"'
                            )
                            _TextNode("h4", slide.title).style("font-size: 1.2rem; font-weight: 700; margin: 0; line-height: 1.3;")
                            if slide.description:
                                _TextNode("p", slide.description).classes("undp-carousel__slide-desc")
                        _TextNode("span", slide.cta_label).classes("undp-cta-link")
                    if slide.on_click:
                        card.on("click", slide.on_click)

            initial_pct = (1 / len(self._slides) * 100.0) if self._slides else 0.0
            self._progress = ProgressBar(initial_pct)

    def step(self, delta: int) -> None:
        if not self._slides:
            return
        self._index = max(0, min(len(self._slides) - 1, self._index + delta))
        self._counter.text = f"{self._index + 1:02d} / {len(self._slides):02d}"
        self._progress.set_value((self._index + 1) / len(self._slides) * 100.0)
        ui.run_javascript(
            f"document.getElementById('{self._track_id}')?.scrollBy({{left: {delta * 376}, behavior: 'smooth'}});"
        )


class FluidImageSizeCarousel(ui.element):
    """UNDP Fluid Image Size Carousel supporting mixed landscape/portrait aspect ratios."""

    def __init__(
        self,
        slides: list[CarouselSlide],
        *,
        heading: str | None = None,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-carousel")
        self._slides = slides
        self._track_id = f"undp-fluid-track-{uuid4().hex[:8]}"

        with self:
            with ui.element("div").classes("undp-carousel__header"):
                if heading:
                    Heading(heading, level=3)
                else:
                    ui.element("div")

                with ui.element("div").classes("undp-carousel__controls"):
                    prev_btn = _TextNode("button", "‹").classes("undp-carousel__arrow").props('type="button" aria-label="Previous"')
                    next_btn = _TextNode("button", "›").classes("undp-carousel__arrow").props('type="button" aria-label="Next"')
                    prev_btn.on("click", lambda: self._scroll(-420))
                    next_btn.on("click", lambda: self._scroll(420))

            with ui.element("div").classes("undp-fluid-track").props(f'id="{self._track_id}"'):
                for slide in self._slides:
                    fig = ui.element("figure").classes("undp-fluid-slide").style("margin: 0;")
                    with fig:
                        ui.element("img").props(f'src="{slide.image_src}" alt="{slide.title}"')
                        _TextNode("figcaption", slide.title).style(
                            "font-size: 0.95rem; font-weight: 700; color: var(--undp-black);"
                        )
                        if slide.description:
                            _TextNode("span", slide.description).style(
                                "font-size: 0.85rem; color: var(--undp-gray-600); max-width: 26rem;"
                            )

    def _scroll(self, px: int) -> None:
        ui.run_javascript(
            f"document.getElementById('{self._track_id}')?.scrollBy({{left: {px}, behavior: 'smooth'}});"
        )


class ImageOnlyCarousel(ui.element):
    """UNDP Full-Width Image-Only Carousel with reactive index, dots, and caption bar."""

    def __init__(self, images: list[GalleryImage]) -> None:
        super().__init__(tag="section")
        self.classes("undp-image-carousel")
        self._images = images
        self._index = 0
        self._render()

    def set_index(self, idx: int) -> None:
        if not self._images:
            return
        self._index = idx % len(self._images)
        self._render()

    def _render(self) -> None:
        self.clear()
        if not self._images:
            return
        current = self._images[self._index]
        with self:
            with ui.element("div").classes("undp-image-carousel__stage"):
                ui.element("img").props(f'src="{current.image_src}" alt="{current.caption}"')

            with ui.element("div").classes("undp-image-carousel__bar"):
                with ui.element("div").style("display: flex; flex-direction: column; gap: 0.2rem;"):
                    caption_line = f"{self._index + 1:02d} / {len(self._images):02d} — {current.caption}"
                    _TextNode("div", caption_line).style("font-size: 0.95rem; font-weight: 700;")
                    if current.credit:
                        _TextNode("div", current.credit).style("font-size: 0.8rem; color: var(--undp-gray-600);")

                with ui.row().classes("items-center gap-4"):
                    with ui.element("div").classes("undp-image-carousel__dots"):
                        for idx in range(len(self._images)):
                            cls = (
                                "undp-image-carousel__dot undp-image-carousel__dot--active"
                                if idx == self._index
                                else "undp-image-carousel__dot"
                            )
                            dot = ui.element("button").classes(cls).props(f'type="button" aria-label="Slide {idx + 1}"')
                            dot.on("click", lambda i=idx: self.set_index(i))

                    with ui.element("div").classes("undp-carousel__controls"):
                        prev_btn = _TextNode("button", "‹").classes("undp-carousel__arrow").props('type="button"')
                        next_btn = _TextNode("button", "›").classes("undp-carousel__arrow").props('type="button"')
                        prev_btn.on("click", lambda: self.set_index(self._index - 1))
                        next_btn.on("click", lambda: self.set_index(self._index + 1))


class StatsSlider(ui.element):
    """UNDP Stats Card Slider for horizontal browsing across impact metrics."""

    def __init__(
        self,
        items: list[StatItem],
        *,
        heading: str | None = None,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-carousel")
        self._items = items
        self._track_id = f"undp-stats-track-{uuid4().hex[:8]}"

        with self:
            with ui.element("div").classes("undp-carousel__header"):
                if heading:
                    Heading(heading, level=3)
                else:
                    ui.element("div")

                with ui.element("div").classes("undp-carousel__controls"):
                    prev_btn = _TextNode("button", "‹").classes("undp-carousel__arrow").props('type="button"')
                    next_btn = _TextNode("button", "›").classes("undp-carousel__arrow").props('type="button"')
                    prev_btn.on("click", lambda: self._scroll(-360))
                    next_btn.on("click", lambda: self._scroll(360))

            with ui.element("div").classes("undp-carousel__track").props(f'id="{self._track_id}"'):
                for item in self._items:
                    accent_hex = ACCENT_HEX[item.accent] if item.accent else "var(--page-accent)"
                    with ui.element("article").classes("undp-stats-slide").style(f"--slide-accent: {accent_hex};"):
                        _TextNode("div", item.value).classes("undp-stats-card__value")
                        _TextNode("h4", item.title).style("margin: 0; font-size: 1.125rem; font-weight: 700;")
                        if item.description:
                            _TextNode("p", item.description).style(
                                "margin: 0; font-size: 0.9rem; line-height: 1.5; color: var(--undp-gray-600);"
                            )

    def _scroll(self, px: int) -> None:
        ui.run_javascript(
            f"document.getElementById('{self._track_id}')?.scrollBy({{left: {px}, behavior: 'smooth'}});"
        )


class LightboxGallery(ui.element):
    """UNDP Responsive Photo Grid with full-screen interactive Lightbox modal."""

    def __init__(self, images: list[GalleryImage]) -> None:
        super().__init__(tag="section")
        self.classes("w-full")
        self._images = images
        self._active_idx = 0

        self._dialog = ui.dialog()
        with self._dialog:
            self._modal_box = ui.element("div").classes("undp-lightbox-modal")

        with self:
            with ui.element("div").classes("undp-lightbox-grid"):
                for idx, img in enumerate(self._images):
                    thumb = ui.element("div").classes("undp-lightbox-thumb")
                    thumb.on("click", lambda i=idx: self.open_at(i))
                    with thumb:
                        ui.element("img").props(f'src="{img.image_src}" alt="{img.caption}"')
                        _TextNode("span", img.tag or "EXPAND").classes("undp-lightbox-thumb__badge")

    def open_at(self, idx: int) -> None:
        if not self._images:
            return
        self._active_idx = idx % len(self._images)
        self._render_modal()
        self._dialog.open()

    def _render_modal(self) -> None:
        item = self._images[self._active_idx]
        self._modal_box.clear()
        with self._modal_box:
            with ui.row().classes("w-full items-center justify-between"):
                _TextNode("span", f"{self._active_idx + 1:02d} / {len(self._images):02d}").style(
                    "font-size: 0.8125rem; font-weight: 700; letter-spacing: 0.08em; color: #a9b1b7;"
                )
                ui.button(icon="close", on_click=self._dialog.close).props("flat round dense").classes("text-white")

            ui.element("img").props(f'src="{item.image_src}" alt="{item.caption}"').style(
                "width: 100%; max-height: 62vh; object-fit: contain; background: #000;"
            )

            with ui.row().classes("w-full items-center justify-between gap-4"):
                with ui.element("div"):
                    _TextNode("div", item.caption).style("font-size: 1rem; font-weight: 700;")
                    if item.credit:
                        _TextNode("div", item.credit).style("font-size: 0.825rem; color: #a9b1b7;")

                with ui.row().classes("gap-2"):
                    CtaButton(
                        "PREV",
                        variant="secondary",
                        small=True,
                        arrow=False,
                        on_click=lambda: self.open_at(self._active_idx - 1),
                    )
                    CtaButton(
                        "NEXT",
                        variant="primary",
                        small=True,
                        arrow=True,
                        on_click=lambda: self.open_at(self._active_idx + 1),
                    )


class ParallaxGallery(ui.element):
    """UNDP Staggered Editorial Story Gallery with sticky narrative panel and offset media plates."""

    def __init__(
        self,
        *,
        eyebrow: str,
        title: str,
        description: str,
        plates: list[GalleryImage],
        cta_label: str | None = None,
        on_cta_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-parallax")

        with self:
            with ui.element("div").classes("undp-parallax__sticky"):
                _TextNode("div", eyebrow).classes("undp-card-tag").style("color: var(--undp-blue);")
                _TextNode("h2", title).style("margin: 0; font-size: 2.1rem; font-weight: 700; line-height: 1.15;")
                _TextNode("p", description).style(
                    "margin: 0; font-size: 1.025rem; line-height: 1.65; color: var(--undp-gray-600);"
                )
                if cta_label:
                    with ui.row().classes("mt-2"):
                        CtaButton(cta_label, variant="primary", arrow=True, on_click=on_cta_click)

            with ui.element("div").classes("undp-parallax__plates"):
                for plate in plates:
                    with ui.element("figure").classes("undp-parallax__plate").style("margin: 0;"):
                        ui.element("img").props(f'src="{plate.image_src}" alt="{plate.caption}"')
                        with ui.element("figcaption").style("padding: 1rem 1.25rem;"):
                            _TextNode("div", plate.caption).style("font-weight: 700; font-size: 0.95rem;")
                            if plate.credit:
                                _TextNode("div", plate.credit).style(
                                    "font-size: 0.8rem; color: var(--undp-gray-600); margin-top: 0.2rem;"
                                )


class OurExpertise(ui.element):
    """UNDP 'Our Expertise' interactive thematic pillar explorer."""

    def __init__(
        self,
        items: list[ExpertiseItem],
        *,
        active_index: int = 0,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-expertise")
        self._items = items
        self._active = max(0, min(len(items) - 1, active_index)) if items else 0
        self._render()

    def select(self, idx: int) -> None:
        if 0 <= idx < len(self._items) and idx != self._active:
            self._active = idx
            self._render()

    def _render(self) -> None:
        self.clear()
        if not self._items:
            return
        current = self._items[self._active]

        with self:
            with ui.element("div").classes("undp-expertise__list"):
                for idx, item in enumerate(self._items):
                    is_active = idx == self._active
                    cls = "undp-expertise__tab undp-expertise__tab--active" if is_active else "undp-expertise__tab"
                    tab_el = ui.element("div").classes(cls).style(
                        f"--pillar-accent: {ACCENT_HEX[item.accent]};"
                    )
                    tab_el.on("click", lambda i=idx: self.select(i))
                    with tab_el:
                        with ui.element("div"):
                            _TextNode("div", item.eyebrow).classes("undp-card-tag").style(
                                f"color: {ACCENT_HEX[item.accent]}; margin-bottom: 0.2rem;"
                            )
                            _TextNode("div", item.title).style("font-size: 1.15rem; font-weight: 700;")
                        ui.icon("east", size="20px").style(
                            f"color: {ACCENT_HEX[item.accent] if is_active else '#a9b1b7'};"
                        )

            with ui.element("div").classes("undp-expertise__stage"):
                ui.element("img").props(f'src="{current.image_src}" alt="{current.title}"')
                with ui.element("div").classes("undp-expertise__stage-body"):
                    _TextNode("div", current.eyebrow).classes("undp-card-tag").style("color: #ffffff; opacity: 0.85;")
                    _TextNode("h3", current.title).style("margin: 0; font-size: 1.875rem; font-weight: 700;")
                    _TextNode("p", current.description).style(
                        "margin: 0; font-size: 1rem; line-height: 1.6; color: rgba(255, 255, 255, 0.9);"
                    )
                    with ui.row().classes("mt-2"):
                        CtaButton(current.cta_label, variant="primary", arrow=True, on_click=current.on_click)