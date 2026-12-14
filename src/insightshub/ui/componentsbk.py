"""Class-based UNDP Design System components for NiceGUI (Native Reactive Architecture).

Includes:
- Step 1: Foundation, Layout & Primitives (UndpPage, PageTitle, Heading, Tag, CtaButton, CtaLink, Chip, ProgressBar, Loader)
- Step 2: Cards (ContentCard, FeaturedCard, PagewideFeaturedContentCard, DownloadCard, BioCard, ImageRevealCard, StatsCard)
- Step 3: Forms & Filters (TextInput, TextArea, Checkbox, RadioGroup, CustomSelect, MultiSelect, ExpandSearch, FilterSearchBar)
- Navigation Helper: UndpTabs
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Callable, Literal
from nicegui import ui
from uuid import uuid4
AccentColor = Literal["blue", "red", "green", "yellow"]

ACCENT_HEX: dict[AccentColor, str] = {
    "blue": "#006eb5",
    "red": "#d12800",
    "green": "#008556",
    "yellow": "#fbc412",
}

# ---------------------------------------------------------------------------
# 1. Official UNDP Typography & Scoped Component Tokens
# ---------------------------------------------------------------------------
ui.add_head_html("""
<style>
@font-face {
    font-family: ProximaNova;
    font-style: normal;
    font-weight: 400;
    font-display: swap;
    src: url("https://cdn.jsdelivr.net/npm/@undp/design-system-assets@2.0.4/fonts/proximanova-regular-webfont.woff2") format("woff2");
}
@font-face {
    font-family: ProximaNova;
    font-style: normal;
    font-weight: 600;
    font-display: swap;
    src: url("https://cdn.jsdelivr.net/npm/@undp/design-system-assets@2.0.4/fonts/proximanova-semibold-webfont.woff2") format("woff2");
}
@font-face {
    font-family: ProximaNova;
    font-style: normal;
    font-weight: 700;
    font-display: swap;
    src: url("https://cdn.jsdelivr.net/npm/@undp/design-system-assets@2.0.4/fonts/proximanova-bold-webfont.woff2") format("woff2");
}

:root {
    --undp-blue: #006eb5;
    --undp-blue-dark: #0468b1;
    --undp-red: #d12800;
    --undp-black: #000000;
    --undp-gray-100: #fafafa;
    --undp-gray-200: #f7f7f7;
    --undp-gray-300: #edeff0;
    --undp-gray-500: #a9b1b7;
    --undp-gray-600: #55606e;
}

.undp-scope {
    font-family: ProximaNova, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    color: var(--undp-black);
    --page-accent: var(--undp-blue);
}

/* --- Step 1: Typography & Page Title --- */
.undp-page-title {
    border-top: 4px solid var(--page-accent);
    padding-top: 1rem;
}
.undp-page-title h1 {
    margin: 0;
    font-size: 2.5rem;
    font-weight: 700;
    line-height: 1.15;
    text-transform: uppercase;
    letter-spacing: -0.01em;
}
.undp-page-title p {
    margin: 0.5rem 0 0 0;
    font-size: 1.125rem;
    color: var(--undp-gray-600);
}
.undp-heading {
    margin: 0;
    font-weight: 700;
    line-height: 1.2;
    color: var(--undp-black);
}
.undp-heading--big {
    font-size: clamp(2.5rem, 5vw, 4.25rem);
    font-weight: 700;
    line-height: 1.05;
    letter-spacing: -0.02em;
    text-transform: uppercase;
}

/* --- Step 1: Buttons, Links & Chips --- */
.undp-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.75rem;
    padding: 0.9rem 1.5rem;
    font-family: ProximaNova, sans-serif;
    font-size: 0.875rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    text-decoration: none;
    border-radius: 0 !important;
    cursor: pointer;
    transition: background-color 0.2s ease;
    border: none;
}
.undp-btn--small {
    padding: 0.55rem 1rem;
    font-size: 0.8125rem;
}
.undp-btn--primary {
    background-color: var(--undp-red);
    color: #ffffff;
}
.undp-btn--primary:hover {
    background-color: #b02200;
}
.undp-btn--secondary {
    background-color: var(--undp-blue);
    color: #ffffff;
}
.undp-btn--secondary:hover {
    background-color: var(--undp-blue-dark);
}
.undp-btn__arrow {
    display: inline-block;
    width: 0.45rem;
    height: 0.45rem;
    border-top: 2px solid currentColor;
    border-right: 2px solid currentColor;
    transform: rotate(45deg);
    transition: transform 0.2s ease;
}
.undp-btn:hover .undp-btn__arrow {
    transform: translateX(4px) rotate(45deg);
}

.undp-cta-link {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.8125rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--undp-black);
    text-decoration: none;
    cursor: pointer;
}
.undp-cta-link::after {
    content: "";
    display: inline-block;
    width: 0.45rem;
    height: 0.45rem;
    border-top: 2px solid var(--undp-red);
    border-right: 2px solid var(--undp-red);
    transform: rotate(45deg);
    transition: transform 0.2s ease, border-color 0.2s ease;
}
.undp-cta-link:hover::after {
    transform: translateX(4px) rotate(45deg);
}

.undp-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.4rem 0.9rem;
    background: var(--undp-gray-200);
    border: 1px solid var(--undp-gray-300);
    border-radius: 999px;
    font-size: 0.8125rem;
    font-weight: 600;
    color: var(--undp-black);
    transition: background-color 0.15s ease, border-color 0.15s ease;
}
.undp-chip--clickable {
    cursor: pointer;
}
.undp-chip--clickable:hover {
    background: var(--undp-gray-300);
    border-color: var(--undp-black);
}

/* --- Step 1: Progress Bar & Loader --- */
.undp-progress {
    width: 100%;
    height: 0.5rem;
    background: var(--undp-gray-300);
    overflow: hidden;
}
.undp-progress__bar {
    height: 100%;
    background: var(--progress-accent, var(--page-accent));
    transition: width 0.25s ease;
}
.undp-loader {
    width: 2.25rem;
    height: 2.25rem;
    border: 4px solid var(--undp-gray-300);
    border-top-color: var(--undp-blue);
    border-radius: 50%;
    animation: undp-spin 0.8s linear infinite;
}
@keyframes undp-spin {
    to { transform: rotate(360deg); }
}

/* --- UNDP Tabs --- */
.undp-tabs .q-tabs__content {
    border-bottom: 1px solid var(--undp-gray-500);
    justify-content: flex-start !important;
}
.undp-tabs .q-tab {
    padding: 0.75rem 1.25rem;
    min-height: 3rem;
    font-family: ProximaNova, sans-serif;
    font-size: 0.875rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--undp-gray-600);
    border-radius: 0 !important;
    transition: color 0.15s ease, background-color 0.15s ease;
}
.undp-tabs .q-tab:hover {
    color: var(--undp-black);
    background-color: var(--undp-gray-200);
}
.undp-tabs .q-tab--active {
    color: var(--undp-black) !important;
}
.undp-tabs .q-tab__indicator {
    height: 3px !important;
    background: var(--undp-red) !important;
}
.undp-tab-panels {
    background: transparent !important;
}
.undp-tab-panels .q-tab-panel {
    padding: 2rem 0 0 0 !important;
}

/* --- Step 2: Cards --- */
.undp-content-card {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
    background: #ffffff;
    border-top: 2px solid var(--undp-black);
    padding: 1.5rem;
    cursor: pointer;
    transition: background-color 0.2s ease, color 0.2s ease;
}
.undp-content-card:hover {
    background-color: var(--card-accent, var(--page-accent));
    color: #ffffff;
}
.undp-card-tag {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 0.85rem;
}
.undp-content-card__img {
    width: 100%;
    aspect-ratio: 16 / 10;
    object-fit: cover;
    margin-bottom: 1.25rem;
}
.undp-content-card__title {
    font-size: 1.35rem;
    font-weight: 600;
    line-height: 1.3;
    margin: 0 0 0.75rem 0;
}
.undp-content-card__desc {
    font-size: 0.95rem;
    line-height: 1.55;
    color: var(--undp-gray-600);
    margin: 0 0 1.5rem 0;
    transition: color 0.2s ease;
}
.undp-content-card:hover .undp-content-card__desc,
.undp-content-card:hover .undp-cta-link {
    color: #ffffff;
}
.undp-content-card:hover .undp-cta-link::after {
    border-color: #ffffff;
    transform: translateX(4px) rotate(45deg);
}

.undp-wide-card {
    background: var(--undp-gray-200);
    border-top: 2px solid var(--undp-black);
    padding: 2rem;
}
.undp-wide-card__grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2.5rem;
    align-items: center;
}
@media (max-width: 768px) {
    .undp-wide-card__grid {
        grid-template-columns: 1fr;
    }
}
.undp-wide-card__title {
    font-size: 1.875rem;
    font-weight: 700;
    line-height: 1.2;
    margin: 0.35rem 0 1rem 0;
}
.undp-wide-card__desc {
    font-size: 1.025rem;
    line-height: 1.6;
    color: var(--undp-gray-600);
    margin: 0 0 1.75rem 0;
}
.undp-wide-card__img {
    width: 100%;
    aspect-ratio: 16 / 10;
    object-fit: cover;
}

.undp-featured-card {
    display: grid;
    grid-template-columns: 1.15fr 1fr;
    background: #ffffff;
    border: 1px solid var(--undp-gray-300);
    border-top: 3px solid var(--undp-black);
}
@media (max-width: 768px) {
    .undp-featured-card {
        grid-template-columns: 1fr;
    }
}
.undp-featured-card__img {
    width: 100%;
    height: 100%;
    min-height: 16rem;
    object-fit: cover;
}
.undp-featured-card__body {
    padding: 2rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.undp-download-card {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 100%;
    background: var(--undp-gray-100);
    border-top: 2px solid var(--undp-black);
    padding: 1.5rem;
    cursor: pointer;
    transition: background-color 0.2s ease;
}
.undp-download-card:hover {
    background: var(--undp-gray-300);
}
.undp-download-card__img {
    width: 100%;
    aspect-ratio: 4 / 3;
    object-fit: cover;
    border: 1px solid var(--undp-gray-300);
    margin-bottom: 1rem;
}

.undp-bio-card {
    display: flex;
    flex-direction: column;
    background: #ffffff;
    border-top: 2px solid var(--undp-black);
    cursor: pointer;
    transition: transform 0.2s ease;
}
.undp-bio-card:hover {
    transform: translateY(-2px);
}
.undp-bio-card__img {
    width: 100%;
    aspect-ratio: 4 / 5;
    object-fit: cover;
    filter: grayscale(15%);
    transition: filter 0.2s ease;
}
.undp-bio-card:hover .undp-bio-card__img {
    filter: grayscale(0%);
}
.undp-bio-card__body {
    padding: 1rem 0;
}

.undp-reveal-card {
    position: relative;
    overflow: hidden;
    aspect-ratio: 16 / 10;
    background: var(--undp-black);
    cursor: pointer;
}
.undp-reveal-card__img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    opacity: 0.85;
    transition: transform 0.35s ease, opacity 0.25s ease;
}
.undp-reveal-card__overlay {
    position: absolute;
    inset: 0;
    padding: 1.75rem;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    background: linear-gradient(to top, rgba(0, 0, 0, 0.88) 0%, rgba(0, 0, 0, 0.2) 65%, transparent 100%);
    color: #ffffff;
    transition: background-color 0.25s ease;
}
.undp-reveal-card__desc {
    max-height: 0;
    opacity: 0;
    overflow: hidden;
    font-size: 0.925rem;
    line-height: 1.5;
    margin: 0;
    transition: max-height 0.25s ease, opacity 0.25s ease, margin 0.25s ease;
}
.undp-reveal-card:hover .undp-reveal-card__img {
    transform: scale(1.04);
    opacity: 0.35;
}
.undp-reveal-card:hover .undp-reveal-card__overlay {
    background: rgba(0, 110, 181, 0.92);
}
.undp-reveal-card:hover .undp-reveal-card__desc {
    max-height: 8rem;
    opacity: 1;
    margin: 0.65rem 0 1rem 0;
}
.undp-reveal-card .undp-cta-link {
    color: #ffffff;
}
.undp-reveal-card .undp-cta-link::after {
    border-color: #ffffff;
}

.undp-stats-card {
    background: var(--undp-gray-200);
    border-top: 4px solid var(--card-accent, var(--page-accent));
    padding: 1.75rem;
    height: 100%;
}
.undp-stats-card__value {
    font-size: 3rem;
    font-weight: 700;
    line-height: 1;
    color: var(--card-accent, var(--page-accent));
    margin-bottom: 0.75rem;
}

/* --- Step 3: Forms & Filters --- */
.undp-field-group {
    display: flex;
    flex-direction: column;
    gap: 0.4rem;
    width: 100%;
}
.undp-field-label {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--undp-black);
}
.undp-field-hint {
    font-size: 0.8125rem;
    color: var(--undp-gray-600);
}
.undp-field .q-field__control {
    border-radius: 0 !important;
    background: #ffffff !important;
}
.undp-field .q-field__control::before {
    border-color: var(--undp-black) !important;
    border-width: 1px !important;
}
.undp-field.q-field--focused .q-field__control::after {
    border-color: var(--undp-blue) !important;
    border-width: 2px !important;
}
.undp-field .q-chip {
    border-radius: 999px !important;
    background: var(--undp-gray-200) !important;
    border: 1px solid var(--undp-gray-500) !important;
    color: var(--undp-black) !important;
    font-weight: 600;
}
.undp-checkbox .q-checkbox__bg {
    border-radius: 0 !important;
    border-color: var(--undp-black) !important;
}
.undp-filter-bar {
    background: var(--undp-gray-200);
    border-top: 2px solid var(--undp-black);
    padding: 1.5rem;
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
}
/* --- Step 4: Navigation & Page Chrome --- */
.undp-site-header {
    width: 100%;
    background: var(--undp-gray-100);
    border-bottom: 1px solid var(--undp-gray-300);
    box-shadow: 0 3px 6px rgba(0, 0, 0, 0.08);
    position: relative;
    z-index: 50;
}
.undp-site-header--sticky {
    position: sticky;
    top: 0;
}
.undp-site-header__inner {
    max-width: 80rem;
    margin: 0 auto;
    height: 6.25rem;
    padding: 0 1.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
}
.undp-site-header__left {
    display: flex;
    align-items: center;
    min-width: 0;
}
.undp-site-header__logo {
    align-self: flex-start;
    margin-right: 1.25rem;
    flex-shrink: 0;
    line-height: 0;
}
.undp-site-header__logo img {
    width: 54px;
    height: 110px;
}
.undp-site-header__brand {
    display: flex;
    flex-direction: column;
    gap: 0.2rem;
    text-decoration: none;
    color: var(--undp-black);
    flex-shrink: 0;
}
.undp-site-header__region {
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--undp-gray-600);
}
.undp-site-header__name {
    font-size: 1.2rem;
    font-weight: 700;
    line-height: 1.15;
}
.undp-site-header__nav {
    display: flex;
    align-items: center;
    gap: 2rem;
    margin-left: 3.5rem;
}
.undp-nav-link {
    position: relative;
    padding: 0.5rem 0;
    font-size: 0.8125rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--undp-black);
    text-decoration: none;
    cursor: pointer;
    white-space: nowrap;
    transition: color 0.15s ease;
}
.undp-nav-link:hover {
    color: var(--undp-blue);
}
.undp-nav-link--active {
    font-weight: 700;
}
.undp-nav-link--active::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    bottom: -2px;
    height: 3px;
    background: var(--undp-red);
}
.undp-site-header__actions {
    margin-left: auto;
    display: flex;
    align-items: center;
    gap: 0.75rem;
    flex-shrink: 0;
}
.undp-mobile-drawer {
    background: var(--undp-gray-200);
    border-top: 1px solid var(--undp-gray-300);
    padding: 1.25rem 1.5rem;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

.undp-global-header {
    width: 100%;
    background: #ffffff;
    border-bottom: 1px solid var(--undp-gray-300);
}
.undp-global-header__inner {
    max-width: 80rem;
    margin: 0 auto;
    padding: 0.75rem 1.5rem;
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: center;
    gap: 1rem;
}

/* --- Breadcrumbs --- */
.undp-breadcrumbs {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.8125rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}
.undp-breadcrumbs__link {
    color: var(--undp-blue);
    text-decoration: none;
    cursor: pointer;
}
.undp-breadcrumbs__link:hover {
    text-decoration: underline;
}
.undp-breadcrumbs__sep {
    color: var(--undp-gray-500);
}
.undp-breadcrumbs__current {
    color: var(--undp-gray-600);
}

/* --- Pagination --- */
.undp-pagination {
    display: inline-flex;
    align-items: center;
    gap: 0.25rem;
}
.undp-page-btn {
    min-width: 2.5rem;
    height: 2.5rem;
    padding: 0 0.65rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 0.875rem;
    font-weight: 700;
    border: 1px solid var(--undp-gray-300);
    background: #ffffff;
    color: var(--undp-black);
    cursor: pointer;
    transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease;
}
.undp-page-btn:hover:not(:disabled) {
    border-color: var(--undp-black);
    background: var(--undp-gray-200);
}
.undp-page-btn--active {
    background: var(--undp-blue) !important;
    border-color: var(--undp-blue) !important;
    color: #ffffff !important;
}
.undp-page-btn:disabled {
    opacity: 0.4;
    cursor: not-allowed;
}

/* --- Language Switcher --- */
.undp-lang-switcher {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    font-size: 0.8125rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--undp-black);
    cursor: pointer;
    padding: 0.4rem 0.65rem;
    border: 1px solid transparent;
    transition: border-color 0.15s ease, background-color 0.15s ease;
}
.undp-lang-switcher:hover {
    border-color: var(--undp-gray-500);
    background: #ffffff;
}

/* --- Sidebar --- */
.undp-sidebar {
    width: 100%;
    background: var(--undp-gray-100);
    border-top: 3px solid var(--undp-black);
    padding: 1.25rem 0;
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
}
.undp-sidebar__section-title {
    padding: 0 1.25rem 0.4rem;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--undp-gray-600);
}
.undp-sidebar__item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.65rem 1.25rem;
    font-size: 0.9375rem;
    font-weight: 600;
    color: var(--undp-black);
    border-left: 4px solid transparent;
    cursor: pointer;
    transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}
.undp-sidebar__item:hover {
    background: var(--undp-gray-200);
    color: var(--undp-blue);
}
.undp-sidebar__item--active {
    background: #ffffff;
    border-left-color: var(--undp-red);
    font-weight: 700;
    color: var(--undp-black);
}

/* --- Footer --- */
.undp-footer {
    width: 100%;
    background: var(--undp-blue);
    color: #ffffff;
    padding: 3rem 1.5rem 2.5rem;
}
.undp-footer--black {
    background: var(--undp-black);
}
.undp-footer--compact {
    padding: 1.5rem 1.5rem 1.25rem;
}
.undp-footer__inner {
    max-width: 80rem;
    margin: 0 auto;
}
.undp-footer__top {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
    padding-bottom: 2rem;
    margin-bottom: 1.5rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.35);
}
.undp-footer--compact .undp-footer__top {
    padding-bottom: 1rem;
    margin-bottom: 1rem;
}
.undp-footer__brand {
    display: flex;
    align-items: center;
    gap: 1rem;
}
.undp-footer__logo img {
    width: 54px;
    height: 110px;
}
.undp-footer--compact .undp-footer__logo img {
    width: 38px;
    height: 78px;
}
.undp-footer__name {
    font-size: 1.25rem;
    font-weight: 600;
    line-height: 1.2;
}
.undp-footer--compact .undp-footer__name {
    font-size: 1.05rem;
}
.undp-footer__bottom {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 1rem 2rem;
    font-size: 0.875rem;
}
.undp-footer__links {
    display: flex;
    flex-wrap: wrap;
    gap: 1rem 2rem;
}
.undp-footer__link {
    color: #ffffff;
    text-decoration: none;
    cursor: pointer;
}
.undp-footer__link:hover {
    text-decoration: underline;
    opacity: 0.9;
}
/* --- Step 5: Hero Banners --- */
.undp-page-hero {
    width: 100%;
    position: relative;
    overflow: hidden;
    border-top: 4px solid var(--hero-accent, var(--page-accent));
    background: var(--undp-gray-200);
}
.undp-page-hero--split {
    display: grid;
    grid-template-columns: 1.05fr 1fr;
    align-items: stretch;
}
@media (max-width: 860px) {
    .undp-page-hero--split {
        grid-template-columns: 1fr;
    }
}
.undp-page-hero__content {
    padding: 3rem 2.5rem;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 1.25rem;
}
.undp-page-hero__eyebrow {
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--hero-accent, var(--page-accent));
}
.undp-page-hero__title {
    margin: 0;
    font-size: clamp(2rem, 3.6vw, 3.1rem);
    font-weight: 700;
    line-height: 1.1;
    letter-spacing: -0.015em;
}
.undp-page-hero__subtitle {
    margin: 0;
    font-size: 1.125rem;
    line-height: 1.6;
    color: var(--undp-gray-600);
    max-width: 42rem;
}
.undp-page-hero__media {
    width: 100%;
    height: 100%;
    min-height: 20rem;
    object-fit: cover;
}

/* Overlay Variant */
.undp-page-hero--overlay {
    min-height: 26rem;
    display: flex;
    align-items: flex-end;
    background: var(--undp-black);
    color: #ffffff;
}
.undp-page-hero--overlay .undp-page-hero__bg {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    opacity: 0.48;
}
.undp-page-hero--overlay .undp-page-hero__scrim {
    position: absolute;
    inset: 0;
    background: linear-gradient(90deg, rgba(0, 0, 0, 0.86) 0%, rgba(0, 0, 0, 0.45) 60%, rgba(0, 0, 0, 0.2) 100%);
}
.undp-page-hero--overlay .undp-page-hero__content {
    position: relative;
    z-index: 2;
    max-width: 52rem;
}
.undp-page-hero--overlay .undp-page-hero__eyebrow {
    color: #ffffff;
    opacity: 0.85;
}
.undp-page-hero--overlay .undp-page-hero__subtitle {
    color: rgba(255, 255, 255, 0.9);
}

/* PageHeroCards */
.undp-hero-cards {
    width: 100%;
}
.undp-hero-cards__banner {
    background: var(--undp-black);
    color: #ffffff;
    padding: 3.5rem 2.5rem 6.5rem;
    border-top: 4px solid var(--hero-accent, var(--page-accent));
    position: relative;
    overflow: hidden;
}
.undp-hero-cards__banner-bg {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    opacity: 0.28;
}
.undp-hero-cards__banner-inner {
    position: relative;
    z-index: 2;
    max-width: 48rem;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}
.undp-hero-cards__grid {
    position: relative;
    z-index: 3;
    margin: -4rem 2rem 0 2rem;
    display: grid;
    gap: 1.5rem;
}
@media (max-width: 860px) {
    .undp-hero-cards__grid {
        margin: -2.5rem 1rem 0 1rem;
        grid-template-columns: 1fr !important;
    }
}
.undp-hero-card-item {
    background: #ffffff;
    border: 1px solid var(--undp-gray-300);
    border-top: 3px solid var(--card-accent, var(--undp-blue));
    padding: 1.75rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 1.25rem;
    cursor: pointer;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
    transition: background-color 0.2s ease, color 0.2s ease, transform 0.2s ease;
}
.undp-hero-card-item:hover {
    background: var(--card-accent, var(--undp-blue));
    color: #ffffff;
    transform: translateY(-3px);
}
.undp-hero-card-item__desc {
    margin: 0.5rem 0 0 0;
    font-size: 0.95rem;
    line-height: 1.55;
    color: var(--undp-gray-600);
    transition: color 0.2s ease;
}
.undp-hero-card-item:hover .undp-hero-card-item__desc,
.undp-hero-card-item:hover .undp-cta-link {
    color: #ffffff;
}
.undp-hero-card-item:hover .undp-cta-link::after {
    border-color: #ffffff;
    transform: translateX(4px) rotate(45deg);
}

/* HomePageHero */
.undp-home-hero {
    width: 100%;
    min-height: 32rem;
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    background: #071929;
    color: #ffffff;
    border-top: 4px solid var(--undp-red);
}
.undp-home-hero__bg {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    opacity: 0.45;
}
.undp-home-hero__scrim {
    position: absolute;
    inset: 0;
    background: linear-gradient(105deg, rgba(4, 24, 44, 0.92) 0%, rgba(4, 24, 44, 0.62) 55%, rgba(4, 24, 44, 0.25) 100%);
}
.undp-home-hero__inner {
    position: relative;
    z-index: 2;
    padding: 4rem 3rem;
    max-width: 54rem;
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
}
.undp-home-hero__tag {
    display: inline-flex;
    align-items: center;
    gap: 0.6rem;
    font-size: 0.8125rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #ffffff;
}
.undp-home-hero__tag::before {
    content: "";
    display: inline-block;
    width: 1.75rem;
    height: 3px;
    background: var(--undp-red);
}
.undp-home-hero__title {
    margin: 0;
    font-size: clamp(2.5rem, 4.8vw, 4.25rem);
    font-weight: 700;
    line-height: 1.05;
    letter-spacing: -0.02em;
    text-transform: uppercase;
}
.undp-home-hero__lead {
    margin: 0;
    font-size: 1.2rem;
    line-height: 1.6;
    color: rgba(255, 255, 255, 0.9);
    max-width: 44rem;
}
/* --- Step 6: Disclosure, Overlays & Editorial --- */

/* Accordion */
.undp-accordion {
    width: 100%;
    border-top: 2px solid var(--undp-black);
}
.undp-accordion__item {
    border-bottom: 1px solid var(--undp-gray-500);
}
.undp-accordion__trigger {
    width: 100%;
    padding: 1.25rem 0.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
    background: transparent;
    border: none;
    text-align: left;
    font-family: ProximaNova, sans-serif;
    font-size: 1.125rem;
    font-weight: 700;
    color: var(--undp-black);
    cursor: pointer;
    transition: color 0.15s ease, background-color 0.15s ease;
}
.undp-accordion__trigger:hover {
    color: var(--undp-blue);
    background: var(--undp-gray-100);
}
.undp-accordion__icon {
    font-size: 1.5rem;
    font-weight: 400;
    line-height: 1;
    color: var(--undp-red);
    flex-shrink: 0;
}
.undp-accordion__panel {
    padding: 0 0.5rem 1.5rem 0.5rem;
    font-size: 0.975rem;
    line-height: 1.65;
    color: var(--undp-gray-600);
}

/* Modal & DownloadModal */
.undp-modal {
    width: 100%;
    max-width: 38rem;
    background: #ffffff;
    border-radius: 0 !important;
    border-top: 4px solid var(--modal-accent, var(--undp-blue));
    box-shadow: 0 20px 48px rgba(0, 0, 0, 0.28);
    padding: 0;
    overflow: hidden;
    font-family: ProximaNova, sans-serif;
    color: var(--undp-black);
}
.undp-modal--wide {
    max-width: 52rem;
}
.undp-modal__header {
    padding: 1.5rem 1.75rem 1rem;
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 1rem;
    border-bottom: 1px solid var(--undp-gray-300);
}
.undp-modal__body {
    padding: 1.5rem 1.75rem;
    max-height: 70vh;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}
.undp-modal__footer {
    padding: 1rem 1.75rem 1.5rem;
    background: var(--undp-gray-100);
    border-top: 1px solid var(--undp-gray-300);
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 0.75rem;
}
.undp-download-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding: 0.9rem 1rem;
    background: var(--undp-gray-200);
    border-left: 3px solid var(--undp-blue);
}

/* Stats Strip */
.undp-stats-strip {
    width: 100%;
    background: var(--undp-gray-200);
    border-top: 3px solid var(--undp-black);
    padding: 2.25rem 2rem;
    display: grid;
    gap: 2rem;
}
@media (max-width: 768px) {
    .undp-stats-strip {
        grid-template-columns: 1fr !important;
    }
}
.undp-stats-strip__item {
    border-left: 3px solid var(--stat-accent, var(--page-accent));
    padding-left: 1.25rem;
    display: flex;
    flex-direction: column;
    gap: 0.45rem;
}
.undp-stats-strip__number {
    font-size: clamp(2.25rem, 3.8vw, 3.25rem);
    font-weight: 700;
    line-height: 1;
    color: var(--stat-accent, var(--page-accent));
}

/* Author Summary */
.undp-author {
    display: flex;
    align-items: flex-start;
    gap: 1.25rem;
    padding: 1.25rem 0;
    border-top: 2px solid var(--undp-black);
    border-bottom: 1px solid var(--undp-gray-300);
}
.undp-author__avatar {
    width: 4rem;
    height: 4rem;
    border-radius: 50%;
    object-fit: cover;
    flex-shrink: 0;
    border: 2px solid var(--undp-gray-300);
}

/* Blockquote */
.undp-blockquote {
    margin: 0;
    padding: 1.75rem 2rem;
    background: var(--undp-gray-100);
    border-left: 5px solid var(--quote-accent, var(--undp-blue));
    display: flex;
    flex-direction: column;
    gap: 1rem;
}
.undp-blockquote__text {
    margin: 0;
    font-size: 1.35rem;
    font-weight: 600;
    line-height: 1.45;
    color: var(--undp-black);
}
.undp-blockquote__cite {
    font-style: normal;
    font-size: 0.9rem;
    color: var(--undp-gray-600);
}

/* UNDP Data Table */
.undp-table {
    width: 100%;
    border-radius: 0 !important;
    box-shadow: none !important;
    border-top: 2px solid var(--undp-black) !important;
    border-bottom: 1px solid var(--undp-gray-500) !important;
    font-family: ProximaNova, sans-serif;
}
.undp-table thead tr {
    background: var(--undp-gray-200);
}
.undp-table thead th {
    font-size: 0.75rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--undp-black) !important;
    border-bottom: 1px solid var(--undp-black) !important;
}
.undp-table tbody td {
    font-size: 0.925rem;
    color: var(--undp-black);
    border-bottom: 1px solid var(--undp-gray-300) !important;
}
.undp-table tbody tr:hover {
    background: var(--undp-gray-100) !important;
}

/* Alert Banner */
.undp-alert {
    width: 100%;
    padding: 1.25rem 1.5rem;
    background: var(--undp-gray-100);
    border: 1px solid var(--undp-gray-300);
    border-left: 5px solid var(--alert-accent, var(--undp-blue));
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 1rem;
}
/* --- Step 7: Carousels & Galleries --- */
.undp-carousel {
    width: 100%;
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
}
.undp-carousel__header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
}
.undp-carousel__controls {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
}
.undp-carousel__arrow {
    width: 2.75rem;
    height: 2.75rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: #ffffff;
    border: 1px solid var(--undp-black);
    color: var(--undp-black);
    font-size: 1.25rem;
    font-weight: 700;
    cursor: pointer;
    transition: background-color 0.15s ease, color 0.15s ease;
}
.undp-carousel__arrow:hover {
    background: var(--undp-black);
    color: #ffffff;
}
.undp-carousel__track {
    display: flex;
    gap: 1.5rem;
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    scroll-behavior: smooth;
    scrollbar-width: none;
    padding-bottom: 0.25rem;
}
.undp-carousel__track::-webkit-scrollbar {
    display: none;
}
.undp-carousel__fixed-slide {
    flex: 0 0 22rem;
    scroll-snap-align: start;
    background: #ffffff;
    border-top: 2px solid var(--undp-black);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 1.25rem;
    cursor: pointer;
    transition: background-color 0.2s ease, color 0.2s ease;
}
.undp-carousel__fixed-slide:hover {
    background: var(--slide-accent, var(--page-accent));
    color: #ffffff;
}
.undp-carousel__fixed-slide:hover .undp-carousel__slide-desc,
.undp-carousel__fixed-slide:hover .undp-cta-link {
    color: #ffffff;
}
.undp-carousel__fixed-slide:hover .undp-cta-link::after {
    border-color: #ffffff;
    transform: translateX(4px) rotate(45deg);
}
.undp-carousel__slide-img {
    width: 100%;
    aspect-ratio: 16 / 10;
    object-fit: cover;
    margin-bottom: 1rem;
}
.undp-carousel__slide-desc {
    font-size: 0.925rem;
    line-height: 1.5;
    color: var(--undp-gray-600);
    margin: 0.5rem 0 1.25rem 0;
    transition: color 0.2s ease;
}

/* Fluid Image Size Carousel */
.undp-fluid-track {
    display: flex;
    align-items: flex-end;
    gap: 1.75rem;
    overflow-x: auto;
    scroll-snap-type: x mandatory;
    scroll-behavior: smooth;
    scrollbar-width: none;
}
.undp-fluid-track::-webkit-scrollbar {
    display: none;
}
.undp-fluid-slide {
    flex: 0 0 auto;
    scroll-snap-align: start;
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
}
.undp-fluid-slide img {
    height: 20rem;
    width: auto;
    max-width: 34rem;
    object-fit: cover;
    border-top: 2px solid var(--undp-black);
}

/* Image-Only Carousel */
.undp-image-carousel {
    width: 100%;
    background: var(--undp-gray-200);
    border-top: 3px solid var(--undp-black);
}
.undp-image-carousel__stage {
    position: relative;
    width: 100%;
    aspect-ratio: 21 / 9;
    min-height: 20rem;
    background: var(--undp-black);
    overflow: hidden;
}
.undp-image-carousel__stage img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}
.undp-image-carousel__bar {
    padding: 1rem 1.5rem;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
}
.undp-image-carousel__dots {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
}
.undp-image-carousel__dot {
    width: 1.75rem;
    height: 4px;
    background: var(--undp-gray-500);
    border: none;
    cursor: pointer;
    transition: background-color 0.15s ease, width 0.15s ease;
}
.undp-image-carousel__dot--active {
    background: var(--undp-red);
    width: 2.5rem;
}

/* Stats Slider */
.undp-stats-slide {
    flex: 0 0 21rem;
    scroll-snap-align: start;
    background: var(--undp-gray-200);
    border-top: 4px solid var(--slide-accent, var(--page-accent));
    padding: 1.75rem;
    display: flex;
    flex-direction: column;
    gap: 0.6rem;
}

/* Lightbox Gallery */
.undp-lightbox-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.25rem;
}
@media (max-width: 768px) {
    .undp-lightbox-grid {
        grid-template-columns: 1fr;
    }
}
.undp-lightbox-thumb {
    position: relative;
    overflow: hidden;
    aspect-ratio: 4 / 3;
    border-top: 2px solid var(--undp-black);
    background: var(--undp-black);
    cursor: pointer;
}
.undp-lightbox-thumb img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.3s ease, opacity 0.25s ease;
}
.undp-lightbox-thumb:hover img {
    transform: scale(1.04);
    opacity: 0.78;
}
.undp-lightbox-thumb__badge {
    position: absolute;
    bottom: 0.75rem;
    right: 0.75rem;
    background: rgba(0, 0, 0, 0.78);
    color: #ffffff;
    padding: 0.35rem 0.65rem;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}
.undp-lightbox-modal {
    width: 100%;
    max-width: 58rem;
    background: #0b0f14;
    color: #ffffff;
    border-radius: 0 !important;
    border-top: 4px solid var(--undp-red);
    padding: 1.5rem;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

/* Parallax / Staggered Gallery */
.undp-parallax {
    display: grid;
    grid-template-columns: 0.95fr 1.25fr;
    gap: 3rem;
    align-items: start;
    border-top: 3px solid var(--undp-black);
    padding-top: 2rem;
}
@media (max-width: 860px) {
    .undp-parallax {
        grid-template-columns: 1fr;
    }
}
.undp-parallax__sticky {
    position: sticky;
    top: 2rem;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}
.undp-parallax__plates {
    display: flex;
    flex-direction: column;
    gap: 2.5rem;
}
.undp-parallax__plate {
    background: var(--undp-gray-100);
    border-top: 2px solid var(--undp-black);
    overflow: hidden;
}
.undp-parallax__plate:nth-child(even) {
    margin-left: 2.5rem;
}
@media (max-width: 860px) {
    .undp-parallax__plate:nth-child(even) {
        margin-left: 0;
    }
}
.undp-parallax__plate img {
    width: 100%;
    aspect-ratio: 16 / 10;
    object-fit: cover;
}

/* Our Expertise Interactive Showcase */
.undp-expertise {
    display: grid;
    grid-template-columns: 1fr 1.25fr;
    background: var(--undp-gray-200);
    border-top: 3px solid var(--undp-black);
}
@media (max-width: 860px) {
    .undp-expertise {
        grid-template-columns: 1fr;
    }
}
.undp-expertise__list {
    display: flex;
    flex-direction: column;
    border-right: 1px solid var(--undp-gray-300);
}
.undp-expertise__tab {
    padding: 1.35rem 1.75rem;
    border-bottom: 1px solid var(--undp-gray-300);
    border-left: 5px solid transparent;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    cursor: pointer;
    background: transparent;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}
.undp-expertise__tab:hover {
    background: #ffffff;
}
.undp-expertise__tab--active {
    background: #ffffff;
    border-left-color: var(--pillar-accent, var(--undp-blue));
}
.undp-expertise__stage {
    position: relative;
    min-height: 24rem;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    background: var(--undp-black);
    color: #ffffff;
    overflow: hidden;
}
.undp-expertise__stage img {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    opacity: 0.42;
}
.undp-expertise__stage-body {
    position: relative;
    z-index: 2;
    padding: 2.25rem;
    background: linear-gradient(to top, rgba(0, 0, 0, 0.9) 0%, rgba(0, 0, 0, 0.35) 75%, transparent 100%);
    display: flex;
    flex-direction: column;
    gap: 0.85rem;
}
</style>
""", shared=True)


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


class PageTitle(ui.element):
    """UNDP Page Title with 4px top accent rule."""

    def __init__(self, title: str, *, subtitle: str | None = None) -> None:
        super().__init__(tag="div")
        self.classes("undp-page-title")
        with self:
            self.title_el = _TextNode("h1", title)
            self.subtitle_el = _TextNode("p", subtitle) if subtitle else None


class Heading(_TextNode):
    """UNDP typographic heading (levels 1–6, with optional oversized display style)."""

    def __init__(
        self,
        text: str,
        *,
        level: Literal[1, 2, 3, 4, 5, 6] = 2,
        big: bool = False,
    ) -> None:
        super().__init__(tag=f"h{level}", text=text)
        self.classes("undp-heading undp-heading--big" if big else "undp-heading")
        if not big:
            sizes = {1: "2.25rem", 2: "1.875rem", 3: "1.5rem", 4: "1.25rem", 5: "1.0625rem", 6: "0.875rem"}
            self.style(f"font-size: {sizes[level]};")


class CtaButton(ui.element):
    """UNDP square-cornered CTA button with optional animated arrow."""

    def __init__(
        self,
        label: str,
        *,
        variant: Literal["primary", "secondary"] = "primary",
        arrow: bool = True,
        small: bool = False,
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="button")
        self.props('type="button"')
        cls = f"undp-btn undp-btn--{variant}"
        if small:
            cls += " undp-btn--small"
        self.classes(cls)
        with self:
            self._label = _TextNode("span", label)
            if arrow:
                ui.element("span").classes("undp-btn__arrow")
        if on_click:
            self.on("click", on_click)

    def set_label(self, text: str) -> None:
        self._label.text = text


class CtaLink(_TextNode):
    """UNDP uppercase inline link with animated red chevron."""

    def __init__(self, label: str, *, on_click: Callable | None = None) -> None:
        super().__init__(tag="a", text=label)
        self.classes("undp-cta-link")
        self.props('href="#"')
        self.on("click.prevent", on_click or (lambda: None))


class Chip(ui.element):
    """UNDP category/filter pill chip with optional remove button."""

    def __init__(
        self,
        label: str,
        *,
        on_click: Callable | None = None,
        on_remove: Callable | None = None,
    ) -> None:
        super().__init__(tag="span")
        self.classes("undp-chip undp-chip--clickable" if on_click else "undp-chip")
        with self:
            self._label = _TextNode("span", label)
            if on_remove:
                close_btn = _TextNode("span", "×").style(
                    "font-weight: 700; font-size: 1rem; line-height: 1; cursor: pointer; padding-left: 0.15rem;"
                )
                close_btn.on("click.stop", on_remove)
        if on_click:
            self.on("click", on_click)


class ProgressBar(ui.element):
    """UNDP horizontal progress bar (0–100%)."""

    def __init__(self, value: float = 0.0, *, accent: AccentColor | None = None) -> None:
        super().__init__(tag="div")
        self.classes("undp-progress")
        if accent:
            self.style(f"--progress-accent: {ACCENT_HEX[accent]};")
        with self:
            self._bar = ui.element("div").classes("undp-progress__bar")
        self.set_value(value)

    def set_value(self, value: float) -> None:
        clamped = max(0.0, min(100.0, float(value)))
        self._bar.style(f"width: {clamped}%;")


class Loader(ui.element):
    """UNDP loading spinner."""

    def __init__(self) -> None:
        super().__init__(tag="div")
        self.classes("undp-loader").props('role="status" aria-label="Loading"')


# ---------------------------------------------------------------------------
# Navigation Helper: UNDP Tabs
# ---------------------------------------------------------------------------
class UndpTabs:
    """UNDP-styled Tabs backed by NiceGUI's reactive ui.tabs + ui.tab_panels."""

    def __init__(self, *, on_change: Callable | None = None) -> None:
        self._tabs = ui.tabs(on_change=on_change).classes("undp-tabs w-full")
        self._panels = ui.tab_panels(self._tabs, animated=False).classes("undp-tab-panels w-full")
        self._first_tab: ui.tab | None = None

    def add_tab(self, label: str, *, active: bool = False) -> ui.tab_panel:
        with self._tabs:
            tab = ui.tab(label)
        if self._first_tab is None or active:
            self._first_tab = tab
            self._tabs.set_value(tab)
            self._panels.set_value(tab)
        with self._panels:
            return ui.tab_panel(tab)


# ---------------------------------------------------------------------------
# 4. Step 2: Cards
# ---------------------------------------------------------------------------
class ContentCard(ui.element):
    """UNDP Content Card with top black rule and full-card accent hover flip."""

    def __init__(
        self,
        *,
        tag: str,
        title: str,
        description: str | None = None,
        image_src: str | None = None,
        cta_label: str = "READ MORE",
        accent: AccentColor | None = None,
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-content-card")
        if accent:
            self.style(f"--card-accent: {ACCENT_HEX[accent]};")

        with self:
            with ui.element("div"):
                _TextNode("div", tag).classes("undp-card-tag")
                if image_src:
                    ui.element("img").classes("undp-content-card__img").props(
                        f'src="{image_src}" alt="{title}"'
                    )
                self.title_el = _TextNode("h3", title).classes("undp-content-card__title")
                if description:
                    self.desc_el = _TextNode("p", description).classes("undp-content-card__desc")

            _TextNode("span", cta_label).classes("undp-cta-link")

        if on_click:
            self.on("click", on_click)


class PagewideFeaturedContentCard(ui.element):
    """UNDP Pagewide Featured Content Card (2-column spotlight)."""

    def __init__(
        self,
        *,
        tag: str,
        title: str,
        description: str,
        image_src: str,
        cta_label: str = "READ MORE",
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-wide-card")
        with self:
            _TextNode("div", tag).classes("undp-card-tag")
            with ui.element("div").classes("undp-wide-card__grid"):
                with ui.element("div"):
                    _TextNode("h2", title).classes("undp-wide-card__title")
                    _TextNode("p", description).classes("undp-wide-card__desc")
                    CtaButton(cta_label, variant="primary", arrow=True, on_click=on_click)
                ui.element("img").classes("undp-wide-card__img").props(
                    f'src="{image_src}" alt="{title}"'
                )


class FeaturedCard(ui.element):
    """UNDP Featured Card with split media and editorial block."""

    def __init__(
        self,
        *,
        tag: str,
        title: str,
        description: str,
        image_src: str,
        cta_label: str = "READ MORE",
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-featured-card")
        with self:
            ui.element("img").classes("undp-featured-card__img").props(
                f'src="{image_src}" alt="{title}"'
            )
            with ui.element("div").classes("undp-featured-card__body"):
                with ui.element("div"):
                    _TextNode("div", tag).classes("undp-card-tag")
                    _TextNode("h3", title).classes("undp-content-card__title")
                    _TextNode("p", description).classes("undp-content-card__desc")
                CtaLink(cta_label, on_click=on_click)


class DownloadCard(ui.element):
    """UNDP Download Card for publications and datasets."""

    def __init__(
        self,
        *,
        title: str,
        file_format: str = "PDF",
        file_size: str | None = None,
        image_src: str | None = None,
        cta_label: str = "DOWNLOAD",
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-download-card")
        meta = f"{file_format} · {file_size}" if file_size else file_format
        with self:
            with ui.element("div"):
                if image_src:
                    ui.element("img").classes("undp-download-card__img").props(
                        f'src="{image_src}" alt="{title}"'
                    )
                _TextNode("div", meta).classes("undp-card-tag").style("color: var(--undp-gray-600);")
                _TextNode("h4", title).classes("undp-content-card__title")
            _TextNode("span", cta_label).classes("undp-cta-link")
        if on_click:
            self.on("click", on_click)


class BioCard(ui.element):
    """UNDP Bio Card for team and specialist profiles."""

    def __init__(
        self,
        *,
        name: str,
        role: str,
        image_src: str,
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-bio-card")
        with self:
            ui.element("img").classes("undp-bio-card__img").props(f'src="{image_src}" alt="{name}"')
            with ui.element("div").classes("undp-bio-card__body"):
                _TextNode("h4", name).style("font-size: 1.125rem; font-weight: 700; margin: 0 0 0.25rem 0;")
                _TextNode("p", role).style("font-size: 0.9rem; color: var(--undp-gray-600); margin: 0;")
        if on_click:
            self.on("click", on_click)


class ImageRevealCard(ui.element):
    """UNDP Image Reveal Card (overlays summary and CTA on hover)."""

    def __init__(
        self,
        *,
        tag: str,
        title: str,
        description: str,
        image_src: str,
        cta_label: str = "READ MORE",
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-reveal-card")
        with self:
            ui.element("img").classes("undp-reveal-card__img").props(f'src="{image_src}" alt="{title}"')
            with ui.element("div").classes("undp-reveal-card__overlay"):
                _TextNode("div", tag).classes("undp-card-tag")
                _TextNode("h3", title).style("font-size: 1.375rem; font-weight: 700; margin: 0;")
                _TextNode("p", description).classes("undp-reveal-card__desc")
                _TextNode("span", cta_label).classes("undp-cta-link")
        if on_click:
            self.on("click", on_click)


class StatsCard(ui.element):
    """UNDP KPI / Impact Stat Card with reactive .set_value()."""

    def __init__(
        self,
        *,
        value: str,
        title: str,
        description: str | None = None,
        accent: AccentColor | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-stats-card")
        if accent:
            self.style(f"--card-accent: {ACCENT_HEX[accent]};")
        with self:
            self.value_el = _TextNode("div", value).classes("undp-stats-card__value")
            _TextNode("h4", title).style("font-size: 1.125rem; font-weight: 700; margin: 0 0 0.5rem 0;")
            if description:
                _TextNode("p", description).style("font-size: 0.925rem; color: var(--undp-gray-600); margin: 0;")

    def set_value(self, value: str) -> None:
        self.value_el.text = value


# ---------------------------------------------------------------------------
# 5. Step 3: Forms & Filters
# ---------------------------------------------------------------------------
class TextInput(ui.element):
    """UNDP square-bordered text input with uppercase tracked label."""

    def __init__(
        self,
        label: str,
        *,
        placeholder: str = "",
        value: str = "",
        hint: str | None = None,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.input = (
                ui.input(placeholder=placeholder, value=value, on_change=on_change)
                .props("outlined dense square")
                .classes("undp-field w-full")
            )
            if hint:
                _TextNode("span", hint).classes("undp-field-hint")

    @property
    def value(self) -> str:
        return self.input.value or ""

    @value.setter
    def value(self, val: str) -> None:
        self.input.set_value(val)


class TextArea(ui.element):
    """UNDP square-bordered multi-line text area."""

    def __init__(
        self,
        label: str,
        *,
        placeholder: str = "",
        value: str = "",
        rows: int = 3,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.input = (
                ui.textarea(placeholder=placeholder, value=value, on_change=on_change)
                .props(f"outlined square rows={rows}")
                .classes("undp-field w-full")
            )

    @property
    def value(self) -> str:
        return self.input.value or ""

    @value.setter
    def value(self, val: str) -> None:
        self.input.set_value(val)


class Checkbox(ui.checkbox):
    """UNDP square checkbox with brand accent color."""

    def __init__(
        self,
        label: str,
        *,
        value: bool = False,
        accent: AccentColor = "blue",
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(text=label, value=value, on_change=on_change)
        color_prop = "secondary" if accent == "red" else "primary"
        self.props(f'color="{color_prop}"').classes("undp-checkbox")


class RadioGroup(ui.element):
    """UNDP radio group with uppercase title and horizontal/vertical layout."""

    def __init__(
        self,
        label: str,
        options: list[str] | dict[Any, str],
        *,
        value: Any = None,
        inline: bool = True,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.radio = ui.radio(options=options, value=value, on_change=on_change).props(
                "inline color=primary" if inline else "color=primary"
            )

    @property
    def value(self) -> Any:
        return self.radio.value


class CustomSelect(ui.element):
    """UNDP single-select dropdown with square control and reactive .value."""

    def __init__(
        self,
        label: str,
        options: list[str] | dict[Any, str],
        *,
        value: Any = None,
        clearable: bool = False,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        props = "outlined dense square"
        if clearable:
            props += " clearable"
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.select = (
                ui.select(options=options, value=value, on_change=on_change)
                .props(props)
                .classes("undp-field w-full")
            )

    @property
    def value(self) -> Any:
        return self.select.value

    @value.setter
    def value(self, val: Any) -> None:
        self.select.set_value(val)


class MultiSelect(ui.element):
    """UNDP multi-select dropdown rendering removable category chips."""

    def __init__(
        self,
        label: str,
        options: list[str] | dict[Any, str],
        *,
        value: list[Any] | None = None,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.select = (
                ui.select(options=options, value=value or [], multiple=True, on_change=on_change)
                .props("outlined dense square use-chips")
                .classes("undp-field w-full")
            )

    @property
    def value(self) -> list[Any]:
        return list(self.select.value or [])

    @value.setter
    def value(self, val: list[Any]) -> None:
        self.select.set_value(val)


class ExpandSearch(ui.element):
    """UNDP search bar with search icon, instant clear button, and Enter/change callback."""

    def __init__(
        self,
        placeholder: str = "Search datasets, apps, and briefs...",
        *,
        value: str = "",
        on_search: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("w-full")
        self._on_search = on_search
        with self:
            self.input = (
                ui.input(
                    placeholder=placeholder,
                    value=value,
                    on_change=lambda e: self._emit(e.value or ""),
                )
                .props("outlined dense square clearable")
                .classes("undp-field w-full")
            )
            with self.input.add_slot("prepend"):
                ui.icon("search").classes("text-black")
            self.input.on("keydown.enter", lambda: self._emit(self.value))

    def _emit(self, query: str) -> None:
        if self._on_search:
            self._on_search(query)

    @property
    def value(self) -> str:
        return self.input.value or ""

    @value.setter
    def value(self, val: str) -> None:
        self.input.set_value(val)


class FilterSearchBar(ui.element):
    """UNDP Filter & Search Bar combining keyword search, multi-select facets,
    removable active filter chips, and one-click reset."""

    def __init__(
        self,
        *,
        facets: dict[str, list[str]],
        search_placeholder: str = "Search by keyword...",
        on_filter: Callable[[dict[str, Any]], Any] | None = None,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-filter-bar w-full")
        self._on_filter = on_filter
        self._selects: dict[str, MultiSelect] = {}

        with self:
            cols = min(len(facets) + 1, 4)
            with ui.grid(columns=cols).classes("w-full gap-4 items-end"):
                with ui.element("div").classes("undp-field-group"):
                    _TextNode("label", "KEYWORD SEARCH").classes("undp-field-label")
                    self.search = ExpandSearch(
                        placeholder=search_placeholder,
                        on_search=lambda _: self._notify(),
                    )

                for facet_name, options in facets.items():
                    self._selects[facet_name] = MultiSelect(
                        facet_name,
                        options,
                        on_change=lambda _: self._notify(),
                    )

            self._chips_row = ui.row().classes("w-full items-center gap-2 flex-wrap")

    def state(self) -> dict[str, Any]:
        return {
            "query": self.search.value.strip(),
            "filters": {k: sel.value for k, sel in self._selects.items() if sel.value},
        }

    def reset(self) -> None:
        self.search.value = ""
        for sel in self._selects.values():
            sel.value = []
        self._notify()

    def _remove_value(self, facet: str, item: str) -> None:
        current = [v for v in self._selects[facet].value if v != item]
        self._selects[facet].value = current

    def _notify(self) -> None:
        current = self.state()
        self._chips_row.clear()
        has_active = bool(current["query"] or current["filters"])
        if has_active:
            with self._chips_row:
                if current["query"]:
                    Chip(
                        f'Search: "{current["query"]}"',
                        on_remove=lambda: setattr(self.search, "value", ""),
                    )
                for facet, values in current["filters"].items():
                    for val in values:
                        Chip(
                            f"{facet}: {val}",
                            on_remove=lambda f=facet, v=val: self._remove_value(f, v),
                        )
                CtaLink("Clear All", on_click=self.reset).style("margin-left: 0.5rem;")

        if self._on_filter:
            self._on_filter(current)

# ---------------------------------------------------------------------------
# 6. Step 4: Navigation & Page Chrome
# ---------------------------------------------------------------------------
UNDP_LOGO_BLUE = "https://cdn.jsdelivr.net/npm/@undp/design-system-assets@2.0.4/images/undp-logo-blue.svg"
UNDP_LOGO_WHITE = "https://cdn.jsdelivr.net/npm/@undp/design-system-assets@2.0.4/images/undp-logo-white.svg"


class LanguageSwitcher(ui.element):
    """UNDP Globe + Language dropdown selector with reactive .value."""

    def __init__(
        self,
        languages: dict[str, str] | None = None,
        *,
        value: str = "en",
        on_change: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="div")
        self._languages = languages or {
            "en": "English",
            "fr": "Français",
            "es": "Español",
            "ar": "العربية",
        }
        self._value = value if value in self._languages else next(iter(self._languages))
        self._on_change = on_change

        self.classes("undp-lang-switcher")
        with self:
            ui.icon("language", size="18px")
            self._label = _TextNode("span", self._languages[self._value])
            ui.icon("expand_more", size="18px")
            with ui.menu().props('anchor="bottom right" self="top right"'):
                for code, name in self._languages.items():
                    ui.menu_item(name, on_click=lambda c=code: self.set_value(c))

    @property
    def value(self) -> str:
        return self._value

    def set_value(self, code: str) -> None:
        if code in self._languages:
            self._value = code
            self._label.text = self._languages[code]
            if self._on_change:
                self._on_change(code)


class CountrySiteHeader(ui.element):
    """UNDP Country / Platform Site Header with hanging blue emblem, two-line
    title, locked left navigation cluster (immune to right-side action resizing),
    and responsive mobile drawer."""

    def __init__(
        self,
        *,
        title: str,
        region: str = "United Nations Development Programme",
        nav_items: list[tuple[str, str]],
        current_path: str = "/",
        logo_src: str = UNDP_LOGO_BLUE,
        home_href: str = "/",
        sticky: bool = False,
        on_navigate: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="header")
        self.classes("undp-site-header undp-site-header--sticky" if sticky else "undp-site-header")
        self._nav_items = nav_items
        self._current_path = current_path
        self._on_navigate = on_navigate
        self._mobile_open = False

        with self:
            with ui.element("div").classes("undp-site-header__inner"):
                # 1. Left Group: Brand + Menu locked together so right-side actions never shift nav
                with ui.element("div").classes("undp-site-header__left"):
                    logo_link = ui.element("a").classes("undp-site-header__logo").props(f'href="{home_href}"')
                    logo_link.on("click.prevent", lambda: self._go(home_href))
                    with logo_link:
                        ui.element("img").props(f'src="{logo_src}" alt="UNDP Logo"')

                    brand_link = ui.element("a").classes("undp-site-header__brand").props(f'href="{home_href}"')
                    brand_link.on("click.prevent", lambda: self._go(home_href))
                    with brand_link:
                        if region:
                            _TextNode("span", region).classes("undp-site-header__region")
                        _TextNode("span", title).classes("undp-site-header__name")

                    self._nav_el = ui.element("nav").classes("undp-site-header__nav gt-sm")
                    self._render_nav_links()

                # 2. Right Group: Custom actions slot + mobile menu button
                with ui.element("div").classes("undp-site-header__actions"):
                    self.actions = ui.row().classes("items-center gap-2")
                    self._menu_btn = (
                        ui.button(icon="menu", on_click=self._toggle_mobile)
                        .props("flat round dense")
                        .classes("lt-md text-black")
                    )

            # 3. Collapsible Mobile Drawer
            self._mobile_drawer = ui.element("div").classes("undp-mobile-drawer lt-md")
            self._mobile_drawer.set_visibility(False)
            with self._mobile_drawer:
                for label, path in self._nav_items:
                    item = _TextNode("a", label).classes("undp-nav-link").props(f'href="{path}"')
                    item.on("click.prevent", lambda p=path: self._go(p))

    def _is_active(self, path: str) -> bool:
        if path.startswith("http"):
            return False
        return self._current_path == path if path == "/" else self._current_path.startswith(path)

    def _render_nav_links(self) -> None:
        self._nav_el.clear()
        with self._nav_el:
            for label, path in self._nav_items:
                cls = "undp-nav-link undp-nav-link--active" if self._is_active(path) else "undp-nav-link"
                link = _TextNode("a", label).classes(cls).props(f'href="{path}"')
                link.on("click.prevent", lambda p=path: self._go(p))

    def set_active_path(self, path: str) -> None:
        self._current_path = path
        self._render_nav_links()

    def _go(self, path: str) -> None:
        self.set_active_path(path)
        self._mobile_open = False
        self._mobile_drawer.set_visibility(False)
        if self._on_navigate:
            self._on_navigate(path)

    def _toggle_mobile(self) -> None:
        self._mobile_open = not self._mobile_open
        self._mobile_drawer.set_visibility(self._mobile_open)


class GlobalHeader(ui.element):
    """UNDP Global Header with centered emblem, left global links, and right utility slot."""

    def __init__(
        self,
        *,
        nav_items: list[tuple[str, str]],
        logo_src: str = UNDP_LOGO_BLUE,
        on_navigate: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="header")
        self.classes("undp-global-header")
        with self:
            with ui.element("div").classes("undp-global-header__inner"):
                with ui.row().classes("items-center gap-6 gt-sm"):
                    for label, path in nav_items:
                        link = _TextNode("a", label).classes("undp-nav-link").props(f'href="{path}"')
                        if on_navigate:
                            link.on("click.prevent", lambda p=path: on_navigate(p))

                with ui.element("div").style("justify-self: center; line-height: 0;"):
                    ui.element("img").props(f'src="{logo_src}" alt="UNDP"').style("width: 40px; height: 82px;")

                self.actions = ui.row().classes("items-center gap-2 justify-end")


class Breadcrumbs(ui.element):
    """UNDP hierarchical breadcrumb trail."""

    def __init__(
        self,
        items: list[tuple[str, str | None]],
        *,
        on_navigate: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="nav")
        self.classes("undp-breadcrumbs").props('aria-label="Breadcrumb"')
        with self:
            for idx, (label, href) in enumerate(items):
                is_last = idx == len(items) - 1
                if is_last or not href:
                    _TextNode("span", label).classes("undp-breadcrumbs__current").props('aria-current="page"')
                else:
                    link = _TextNode("a", label).classes("undp-breadcrumbs__link").props(f'href="{href}"')
                    if on_navigate:
                        link.on("click.prevent", lambda h=href: on_navigate(h))
                    _TextNode("span", "/").classes("undp-breadcrumbs__sep")


class Pagination(ui.element):
    """UNDP numbered pagination bar with reactive .page and on_change callback."""

    def __init__(
        self,
        total_pages: int,
        *,
        page: int = 1,
        on_change: Callable[[int], Any] | None = None,
    ) -> None:
        super().__init__(tag="nav")
        self.classes("undp-pagination").props('aria-label="Pagination"')
        self._total_pages = max(1, total_pages)
        self._page = max(1, min(self._total_pages, page))
        self._on_change = on_change
        self._render()

    @property
    def page(self) -> int:
        return self._page

    def set_page(self, page: int) -> None:
        target = max(1, min(self._total_pages, page))
        if target != self._page:
            self._page = target
            self._render()
            if self._on_change:
                self._on_change(self._page)

    def _visible_pages(self) -> list[int | None]:
        if self._total_pages <= 7:
            return list(range(1, self._total_pages + 1))
        pages: list[int | None] = [1]
        if self._page > 3:
            pages.append(None)
        for p in range(max(2, self._page - 1), min(self._total_pages, self._page + 2)):
            pages.append(p)
        if self._page < self._total_pages - 2:
            pages.append(None)
        pages.append(self._total_pages)
        return pages

    def _render(self) -> None:
        self.clear()
        with self:
            prev_btn = _TextNode("button", "‹").classes("undp-page-btn").props('type="button" aria-label="Previous"')
            if self._page <= 1:
                prev_btn.props("disabled")
            else:
                prev_btn.on("click", lambda: self.set_page(self._page - 1))

            for item in self._visible_pages():
                if item is None:
                    _TextNode("span", "…").classes("px-2 text-[#55606e] font-bold")
                else:
                    cls = "undp-page-btn undp-page-btn--active" if item == self._page else "undp-page-btn"
                    btn = _TextNode("button", str(item)).classes(cls).props('type="button"')
                    btn.on("click", lambda p=item: self.set_page(p))

            next_btn = _TextNode("button", "›").classes("undp-page-btn").props('type="button" aria-label="Next"')
            if self._page >= self._total_pages:
                next_btn.props("disabled")
            else:
                next_btn.on("click", lambda: self.set_page(self._page + 1))


class Sidebar(ui.element):
    """UNDP multi-section vertical navigation sidebar."""

    def __init__(
        self,
        sections: dict[str, list[tuple[str, str]]],
        *,
        active_key: str | None = None,
        on_select: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="aside")
        self.classes("undp-sidebar")
        self._sections = sections
        self._active_key = active_key
        self._on_select = on_select
        self._render()

    def set_active(self, key: str) -> None:
        self._active_key = key
        self._render()
        if self._on_select:
            self._on_select(key)

    def _render(self) -> None:
        self.clear()
        with self:
            for section_title, items in self._sections.items():
                with ui.element("div"):
                    _TextNode("div", section_title).classes("undp-sidebar__section-title")
                    for label, key in items:
                        is_active = key == self._active_key
                        cls = "undp-sidebar__item undp-sidebar__item--active" if is_active else "undp-sidebar__item"
                        row = ui.element("div").classes(cls)
                        row.on("click", lambda k=key: self.set_active(k))
                        with row:
                            _TextNode("span", label)
                            if is_active:
                                ui.icon("chevron_right", size="18px").classes("text-[#d12800]")


class Footer(ui.element):
    """UNDP Footer (Official Blue or Black variant, with optional compact low-height mode)."""

    def __init__(
        self,
        *,
        brand_lines: tuple[str, str] = ("United Nations", "Development Programme"),
        links: list[tuple[str, str]] | None = None,
        social_links: list[tuple[str, str]] | None = None,
        copyright_text: str = "© United Nations Development Programme",
        variant: Literal["blue", "black"] = "blue",
        compact: bool = False,
        logo_src: str = UNDP_LOGO_WHITE,
    ) -> None:
        super().__init__(tag="footer")
        classes = ["undp-footer"]
        if variant == "black":
            classes.append("undp-footer--black")
        if compact:
            classes.append("undp-footer--compact")
        self.classes(" ".join(classes))

        footer_links = links or [
            ("About UNDP", "https://www.undp.org/about-us"),
            ("Terms of Use", "https://www.undp.org/copyright-terms-use"),
            ("Privacy Policy", "https://www.undp.org/privacy-policy"),
        ]

        with self:
            with ui.element("div").classes("undp-footer__inner"):
                with ui.element("div").classes("undp-footer__top"):
                    with ui.element("div").classes("undp-footer__brand"):
                        with ui.link(target="https://www.undp.org", new_tab=True).style("line-height: 0;"):
                            ui.element("img").props(f'src="{logo_src}" alt="UNDP Logo"').classes("undp-footer__logo")
                        with ui.element("div").classes("undp-footer__name"):
                            _TextNode("div", brand_lines[0])
                            _TextNode("div", brand_lines[1])

                    if social_links:
                        with ui.row().classes("items-center gap-4"):
                            for name, url in social_links:
                                ui.link(name, url, new_tab=True).classes("undp-footer__link text-xs uppercase font-bold tracking-wider")

                with ui.element("div").classes("undp-footer__bottom"):
                    _TextNode("span", copyright_text)
                    with ui.element("nav").classes("undp-footer__links"):
                        for label, url in footer_links:
                            ui.link(label, url, new_tab=url.startswith("http")).classes("undp-footer__link")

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
# ---------------------------------------------------------------------------
# 8. Step 6: Disclosure, Overlays & Editorial
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class DownloadAsset:
    """Single downloadable file entry for DownloadModal."""

    label: str
    file_format: str = "PDF"
    file_size: str | None = None
    on_download: Callable | None = None


@dataclass(frozen=True)
class StatItem:
    """Single metric item inside a Stats strip."""

    value: str
    title: str
    description: str | None = None
    accent: AccentColor | None = None


class Accordion(ui.element):
    """UNDP expandable Accordion supporting single- or multi-expand mode and
    arbitrary nested NiceGUI children inside each panel."""

    def __init__(self, *, multi_expand: bool = False) -> None:
        super().__init__(tag="div")
        self.classes("undp-accordion")
        self._multi_expand = multi_expand
        self._items: list[dict[str, Any]] = []

    def add_item(
        self,
        title: str,
        body: str | None = None,
        *,
        expanded: bool = False,
    ) -> ui.element:
        """Add an accordion section and return its panel container for `with` nesting."""
        with self:
            with ui.element("div").classes("undp-accordion__item"):
                trigger = ui.element("button").classes("undp-accordion__trigger").props(
                    f'type="button" aria-expanded="{"true" if expanded else "false"}"'
                )
                with trigger:
                    _TextNode("span", title)
                    icon_el = _TextNode("span", "−" if expanded else "+").classes("undp-accordion__icon")

                panel = ui.element("div").classes("undp-accordion__panel")
                panel.set_visibility(expanded)
                if body is not None:
                    with panel:
                        _TextNode("p", body).style("margin: 0;")

        record = {"open": expanded, "trigger": trigger, "icon": icon_el, "panel": panel}
        self._items.append(record)
        trigger.on("click", lambda r=record: self._toggle(r))
        return panel

    def _set_state(self, record: dict[str, Any], is_open: bool) -> None:
        record["open"] = is_open
        record["panel"].set_visibility(is_open)
        record["icon"].text = "−" if is_open else "+"
        record["trigger"].props(f'aria-expanded="{"true" if is_open else "false"}"')

    def _toggle(self, target: dict[str, Any]) -> None:
        next_state = not target["open"]
        if next_state and not self._multi_expand:
            for item in self._items:
                if item is not target and item["open"]:
                    self._set_state(item, False)
        self._set_state(target, next_state)

    def expand_all(self) -> None:
        for item in self._items:
            self._set_state(item, True)

    def collapse_all(self) -> None:
        for item in self._items:
            self._set_state(item, False)


class Modal:
    """UNDP square-cornered Modal dialog with top accent rule, body slot, and footer slot."""

    def __init__(
        self,
        title: str,
        *,
        eyebrow: str | None = None,
        wide: bool = False,
        persistent: bool = False,
        accent: AccentColor = "blue",
    ) -> None:
        self.dialog = ui.dialog()
        if persistent:
            self.dialog.props("persistent")

        with self.dialog:
            card_cls = "undp-modal undp-modal--wide" if wide else "undp-modal"
            with ui.element("div").classes(card_cls).style(f"--modal-accent: {ACCENT_HEX[accent]};"):
                with ui.element("div").classes("undp-modal__header"):
                    with ui.element("div"):
                        if eyebrow:
                            _TextNode("div", eyebrow).classes("undp-card-tag").style(
                                f"color: {ACCENT_HEX[accent]}; margin-bottom: 0.35rem;"
                            )
                        self.title_el = _TextNode("h3", title).style(
                            "margin: 0; font-size: 1.5rem; font-weight: 700; line-height: 1.2;"
                        )
                    ui.button(icon="close", on_click=self.close).props("flat round dense").classes("text-black")

                self.body = ui.element("div").classes("undp-modal__body")
                self.footer = ui.element("div").classes("undp-modal__footer")

    def open(self) -> None:
        self.dialog.open()

    def close(self) -> None:
        self.dialog.close()


class DownloadModal(Modal):
    """UNDP Publication / Dataset Download Modal with asset list and metadata badges."""

    def __init__(
        self,
        title: str,
        *,
        description: str | None = None,
        assets: list[DownloadAsset],
        eyebrow: str = "PUBLICATION & DATA DOWNLOAD",
        accent: AccentColor = "blue",
    ) -> None:
        super().__init__(title, eyebrow=eyebrow, wide=False, accent=accent)

        with self.body:
            if description:
                _TextNode("p", description).style(
                    "margin: 0; font-size: 0.975rem; line-height: 1.6; color: var(--undp-gray-600);"
                )
            for asset in assets:
                meta = f"{asset.file_format} · {asset.file_size}" if asset.file_size else asset.file_format
                with ui.element("div").classes("undp-download-row"):
                    with ui.element("div"):
                        _TextNode("div", asset.label).style("font-weight: 700; font-size: 0.95rem;")
                        _TextNode("div", meta).style(
                            "font-size: 0.75rem; font-weight: 700; letter-spacing: 0.05em; "
                            "text-transform: uppercase; color: var(--undp-gray-600); margin-top: 0.2rem;"
                        )
                    CtaButton(
                        "DOWNLOAD",
                        variant="primary",
                        small=True,
                        arrow=False,
                        on_click=asset.on_download,
                    )

        with self.footer:
            CtaButton("CLOSE", variant="secondary", small=True, arrow=False, on_click=self.close)


class Stats(ui.element):
    """UNDP Multi-Column Impact & Key Figures strip with reactive .set_value()."""

    def __init__(self, items: list[StatItem | tuple[str, str, str | None]]) -> None:
        super().__init__(tag="section")
        normalized: list[StatItem] = [
            it if isinstance(it, StatItem) else StatItem(value=it[0], title=it[1], description=it[2] if len(it) > 2 else None)
            for it in items
        ]
        cols = max(1, min(len(normalized), 4))
        self.classes("undp-stats-strip").style(f"grid-template-columns: repeat({cols}, minmax(0, 1fr));")
        self._value_nodes: list[_TextNode] = []

        with self:
            for item in normalized:
                col_el = ui.element("div").classes("undp-stats-strip__item")
                if item.accent:
                    col_el.style(f"--stat-accent: {ACCENT_HEX[item.accent]};")
                with col_el:
                    num_node = _TextNode("div", item.value).classes("undp-stats-strip__number")
                    self._value_nodes.append(num_node)
                    _TextNode("h4", item.title).style("margin: 0; font-size: 1.0625rem; font-weight: 700;")
                    if item.description:
                        _TextNode("p", item.description).style(
                            "margin: 0; font-size: 0.9rem; line-height: 1.5; color: var(--undp-gray-600);"
                        )

    def set_value(self, index: int, value: str) -> None:
        if 0 <= index < len(self._value_nodes):
            self._value_nodes[index].text = value


class AuthorSummary(ui.element):
    """UNDP Editorial Author / Contributor byline and bio summary."""

    def __init__(
        self,
        *,
        name: str,
        role: str,
        avatar_src: str | None = None,
        published_date: str | None = None,
        bio: str | None = None,
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-author")
        if on_click:
            self.classes("cursor-pointer")
            self.on("click", on_click)

        with self:
            if avatar_src:
                ui.element("img").classes("undp-author__avatar").props(f'src="{avatar_src}" alt="{name}"')
            with ui.element("div").style("display: flex; flex-direction: column; gap: 0.25rem;"):
                if published_date:
                    _TextNode("span", published_date).classes("undp-card-tag").style(
                        "color: var(--undp-gray-600); margin-bottom: 0.15rem;"
                    )
                _TextNode("h4", name).style("margin: 0; font-size: 1.125rem; font-weight: 700;")
                _TextNode("div", role).style("font-size: 0.9rem; font-weight: 600; color: var(--undp-blue);")
                if bio:
                    _TextNode("p", bio).style(
                        "margin: 0.45rem 0 0 0; font-size: 0.925rem; line-height: 1.55; color: var(--undp-gray-600);"
                    )


class Blockquote(ui.element):
    """UNDP Editorial Pull-Quote with 5px left accent bar and attribution."""

    def __init__(
        self,
        quote: str,
        *,
        author: str,
        role: str | None = None,
        accent: AccentColor = "blue",
    ) -> None:
        super().__init__(tag="blockquote")
        self.classes("undp-blockquote").style(f"--quote-accent: {ACCENT_HEX[accent]};")
        with self:
            _TextNode("p", f"“{quote}”").classes("undp-blockquote__text")
            cite_text = f"— {author}, {role}" if role else f"— {author}"
            _TextNode("cite", cite_text).classes("undp-blockquote__cite")


class UndpTable(ui.element):
    """UNDP Data Table backed by NiceGUI's reactive ui.table with square institutional styling."""

    def __init__(
        self,
        *,
        columns: list[dict[str, Any] | tuple[str, str] | str],
        rows: list[dict[str, Any]],
        row_key: str = "id",
        pagination: int | None = None,
        on_row_click: Callable[[dict[str, Any]], Any] | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("w-full")

        normalized_cols: list[dict[str, Any]] = []
        for col in columns:
            if isinstance(col, dict):
                normalized_cols.append(col)
            elif isinstance(col, tuple):
                field, label = col
                normalized_cols.append({"name": field, "label": label, "field": field, "align": "left", "sortable": True})
            else:
                normalized_cols.append({"name": col, "label": col.replace("_", " ").title(), "field": col, "align": "left", "sortable": True})

        with self:
            self.table = ui.table(
                columns=normalized_cols,
                rows=rows,
                row_key=row_key,
                pagination=pagination,
            ).classes("undp-table")

        if on_row_click:
            self.table.on("rowClick", lambda e: on_row_click(e.args[1]))

    @property
    def rows(self) -> list[dict[str, Any]]:
        return self.table.rows

    def update_rows(self, rows: list[dict[str, Any]]) -> None:
        self.table.update_rows(rows)


class Alert(ui.element):
    """UNDP Status Callout / Alert Banner (info, success, warning, error)."""

    _VARIANT_META: dict[str, tuple[str, str]] = {
        "info": ("#006eb5", "info"),
        "success": ("#008556", "check_circle"),
        "warning": ("#d97706", "warning"),
        "error": ("#d12800", "lock_outline"),
    }

    def __init__(
        self,
        *,
        title: str,
        message: str,
        variant: Literal["info", "success", "warning", "error"] = "info",
        eyebrow: str | None = None,
        cta_label: str | None = None,
        on_cta_click: Callable | None = None,
        dismissible: bool = False,
    ) -> None:
        super().__init__(tag="div")
        color_hex, icon_name = self._VARIANT_META[variant]
        self.classes("undp-alert").style(f"--alert-accent: {color_hex};")

        with self:
            with ui.row().classes("items-start gap-4 no-wrap"):
                ui.icon(icon_name, size="26px").style(f"color: {color_hex}; margin-top: 0.15rem; flex-shrink: 0;")
                with ui.element("div").style("display: flex; flex-direction: column; gap: 0.35rem;"):
                    if eyebrow:
                        _TextNode("div", eyebrow).classes("undp-card-tag").style(
                            f"color: {color_hex}; margin-bottom: 0.1rem;"
                        )
                    _TextNode("h4", title).style("margin: 0; font-size: 1.125rem; font-weight: 700;")
                    _TextNode("p", message).style(
                        "margin: 0; font-size: 0.9375rem; line-height: 1.55; color: var(--undp-gray-600);"
                    )
                    if cta_label:
                        with ui.row().classes("mt-2"):
                            CtaButton(
                                cta_label,
                                variant="secondary" if variant != "error" else "primary",
                                small=True,
                                on_click=on_cta_click,
                            )

            if dismissible:
                ui.button(icon="close", on_click=lambda: self.set_visibility(False)).props("flat round dense").classes("text-black")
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