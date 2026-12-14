from typing import Literal
from nicegui import ui
from pathlib import Path

AccentColor = Literal["blue", "red", "green", "yellow"]

ACCENT_HEX: dict[AccentColor, str] = {
    "blue": "#006eb5",
    "red": "#d12800",
    "green": "#008556",
    "yellow": "#fbc412",
}



UNDP_DS_VERSION = "2.0.4"
UNDP_CDN = f"https://cdn.jsdelivr.net/npm/@undp/design-system-assets@{UNDP_DS_VERSION}"
_CSS_PATH = Path(__file__).resolve().parent.parent / "static" / "undp_components.css"

def register_undp_assets() -> None:
    version = int(_CSS_PATH.stat().st_mtime) if _CSS_PATH.exists() else 1
    ui.add_head_html(
        f'<link rel="stylesheet" href="/static/undp_components.css?v={version}">',
        shared=True,
    )

# ---------------------------------------------------------------------------
# 2. Internal Text Helper
# ---------------------------------------------------------------------------
class _TextNode(ui.element):
    """Safe semantic HTML leaf node using textContent (no raw HTML injection)."""

    def __init__(self, tag: str, text: str = "") -> None:
        super().__init__(tag=tag)
        self._text = str(text)
        self._props["textContent"] = self._text

    @property
    def text(self) -> str:
        return self._text

    @text.setter
    def text(self, value: str) -> None:
        self._text = str(value)
        self._props["textContent"] = self._text
        self.update()


# ---------------------------------------------------------------------------
# 3. Step 1: Foundation, Layout & Primitives
# ---------------------------------------------------------------------------
class UndpPage(ui.element):
    """Pure UNDP page container with centered max-width and page-level accent color."""

    def __init__(self, *, accent: AccentColor = "blue", max_width: str = "80rem") -> None:
        ui.query(".nicegui-content").classes(remove="p-4").style("padding: 0; gap: 0;")
        super().__init__(tag="main")
        self.classes("undp-scope").style(
            f"--page-accent: {ACCENT_HEX[accent]}; width: 100%; max-width: {max_width}; "
            "margin: 0 auto; padding: 2.5rem 1.5rem 4rem; display: flex; flex-direction: column; gap: 2rem;"
        )

