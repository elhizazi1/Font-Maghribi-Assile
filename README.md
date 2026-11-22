<div align="center">

<img src="assets/icon-192.png" alt="Maghribi Assile emblem" width="104" />

# Maghribi Assile · مغربي أصيل

**A Moroccan-inspired Arabic & Latin typeface for the web, design, and open-source projects.**

[**English**](README.md) · [**العربية**](README.ar.md)

[![License: OFL 1.1](https://img.shields.io/badge/license-OFL--1.1-0d766e)](OFL.txt) [![Weights](https://img.shields.io/badge/weights-9%20static%20%2B%20variable-c8a65d)](WEIGHTS.md) [![Font validation](https://img.shields.io/badge/CI-GitHub%20Actions-2088ff)](.github/workflows/validate.yml)

[**Try the type lab**](index.html) · [**Get fonts**](fonts/) · [**Contribute**](CONTRIBUTING.md) · [**Release notes**](RELEASE_NOTES.md)

<img src="assets/og-image.png" alt="Maghribi Assile specimen preview" width="720" />

</div>

## Made for expressive typography

Maghribi Assile brings a Moroccan-inspired visual character to Arabic and Latin typography. Use it to explore editorial layouts, identities, interfaces, posters, and multilingual compositions. Its browser-based **Type Lab** lets you compare weights, test punctuation and numbers, adjust spacing and size, and preview text locally without a server.

> **Development status:** Regular is the source style; the other eight weights are **algorithmically generated experimental weights**, not independently hand-drawn designs. Inspect results carefully before production use, especially heavy weights, joins, diacritics, and punctuation.

## Explore the family

| Weight | Value | Status |
|:--|--:|:--|
| Thin | 100 | Experimental |
| ExtraLight | 200 | Experimental |
| Light | 300 | Experimental |
| Regular | 400 | Source style |
| Medium | 500 | Experimental |
| SemiBold | 600 | Experimental |
| Bold | 700 | Experimental |
| ExtraBold | 800 | Experimental |
| Black | 900 | Experimental |

A variable font with a `wght` axis from **100 to 900** is also included. See [WEIGHTS.md](WEIGHTS.md) for the family details.

## Start using it

**Designers and everyday users:** download a `.ttf` from [`fonts/ttf/`](fonts/ttf/) and install it using your operating system's font manager. Open [`index.html`](index.html) in a browser to test the typeface without installing any tooling. Font installation and rendering vary by application.

**Web developers:** use the supplied stylesheets and keep the repository's folder structure when referencing relative URLs:

```html
<link rel="stylesheet" href="css/maghribi-assile.css">
<!-- Alternative: css/maghribi-assile-variable.css -->
```

```css
body {
  font-family: "Maghribi Assile", serif;
  font-weight: 400;
}
.hero-title { font-weight: 700; }
```

The static webfonts are in [`fonts/woff2/`](fonts/woff2/), and the variable TTF/WOFF2 builds are in [`fonts/variable/`](fonts/variable/). Use the variable stylesheet **instead of** the static stylesheet if you want to load only the variable family definition.

## For contributors and type developers

The repository includes the original source snapshot, generated masters, a designspace, build scripts, and validation scripts. To run the checks:

```bash
python -m pip install -r requirements.txt
python scripts/verify.py
python scripts/verify_symbols.py
```

To regenerate weights:

```bash
python scripts/build_weights.py
```

**Important:** regeneration can overwrite generated font outputs. Review the script, retain a backup, and compare glyphs visually before committing. Some symbol-repair scripts depend on a locally installed DejaVu Serif font; consult their source and [`SYMBOL_OUTLINES_LICENSE.txt`](SYMBOL_OUTLINES_LICENSE.txt) before re-running them. Automated checks do not replace visual QA.

For bug reports, include the exact characters, font weight, platform/browser, screenshot, and steps to reproduce. Follow [CONTRIBUTING.md](CONTRIBUTING.md); use GitHub Issues and pull requests **after publishing this project to a repository**.

## Repository guide

| Path | Purpose |
|:--|:--|
| [`index.html`](index.html) | Offline interactive type lab |
| [`fonts/ttf/`](fonts/ttf/) | Desktop-ready static fonts |
| [`fonts/woff2/`](fonts/woff2/) | Web-ready static fonts |
| [`fonts/variable/`](fonts/variable/) | Variable font files |
| [`css/`](css/) | Ready-to-use `@font-face` stylesheets |
| [`sources/`](sources/) | Source TTX, designspace, and masters |
| [`scripts/`](scripts/) | Build and verification tools |
| [`specimen/weights.png`](specimen/weights.png) | Weight specimen |
| [`RELEASE_NOTES.md`](RELEASE_NOTES.md) | Changes and symbol corrections |

## Limitations and quality

The generated family needs further manual refinement. In particular, heavy-weight dot proportions, fine Arabic joins, overlap cleanup, vertical metrics/clipping, and comprehensive FontBakery validation remain documented limitations. Consult [WEIGHTS.md](WEIGHTS.md), [RELEASE_NOTES.md](RELEASE_NOTES.md), and the build notes before distributing in a high-stakes production environment. Not every Unicode character is covered; unsupported characters may fall back to a different font.

## License and credits

Copyright © 2026 **Jamal El Hizazi (SiwaneXYZ)**. Maghribi Assile is distributed under the [SIL Open Font License 1.1](OFL.txt). Some corrected symbol outlines were adapted from **DejaVu Serif** under the accompanying [symbol outlines license](SYMBOL_OUTLINES_LICENSE.txt). Review both licenses when redistributing modified font files.

Created in the RawanIDE project ecosystem. Contributions from type designers, developers, testers, and users are welcome.

## Release history

See [CHANGELOG.md](CHANGELOG.md) and [release notes](RELEASE_NOTES.md). Current package: **v1.0.1**.
