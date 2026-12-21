// Mobile navigation for the UNDP Design System country header.
// Uses the design system's own state classes (.mobile-nav.show, .menu-hamburger.is-active)
// and locks page scroll while the panel is open.
function undpToggleNav(open) {
    const panel = document.querySelector(".country-header .mobile-nav");
    if (!panel) return;
    const isOpen = panel.classList.toggle("show", open);
    document.body.classList.toggle("ihub-nav-open", isOpen);
    document.querySelectorAll(".country-header .menu-hamburger").forEach((button) => {
        button.classList.toggle("is-active", isOpen);
        button.setAttribute("aria-expanded", String(isOpen));
        button.setAttribute("aria-label", isOpen ? "Close menu" : "Open menu");
    });
}

document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") undpToggleNav(false);
});

document.addEventListener("click", (event) => {
    if (event.target.closest(".country-header .mobile-nav a")) undpToggleNav(false);
});
