# Balaio — Free minimal Blogger theme

> **[Release candidate v0.3.0-rc.1](https://github.com/erickfaria/balaio-theme/releases/tag/v0.3.0-rc.1)** · [Validation record](docs/en/VALIDATION.md) · [Upgrade and rollback](docs/en/RELEASE.md)

**[English](README.md) · [Português brasileiro](README.pt-BR.md)**

See Balaio in use on **[Balaio Científico](https://www.balaiocientifico.com/)**, a Brazilian science blog. Explore a [step-by-step Jamovi tutorial with code and a table](https://www.balaiocientifico.com/2026/12/anova-fatorial-no-jamovi-entender.html) or see how [a single data point changes a regression line](https://www.balaiocientifico.com/2026/12/correlacao-de-pearson-e-regressao.html). Both articles are in Portuguese. The live blog updates independently of GitHub releases.

A **free Blogger XML template**: minimal, responsive, open source and easy to customize. Original editorial design with pastel green and sand, readable typography and a technical SEO foundation for personal blogs and science communication.

[Discover and covers](docs/en/DISCOVER.md) · [SVG, code and editorial components](docs/en/EDITORIAL.md) · [Accessibility](docs/en/ACCESSIBILITY.md) · [SEO and Blogger limits](docs/en/SEO.md)

**MIT licensed.** Use, modify and redistribute it, including for commercial projects. Keep the copyright and license notices with copies or substantial portions of the code. No visible site credit or paid permission is required by MIT. The software is provided without warranty. [Read the license](LICENSE) · [MIT explained by OSI](https://opensource.org/license/mit).

> [Portuguese XML](https://raw.githubusercontent.com/erickfaria/balaio-theme/v0.3.0-rc.1/theme/balaio.xml) · [English XML](https://raw.githubusercontent.com/erickfaria/balaio-theme/v0.3.0-rc.1/theme/balaio.en.xml) · [PR #28](https://github.com/erickfaria/balaio-theme/pull/28)
>
> [About Balaio Científico](https://www.balaiocientifico.com/p/sobre-o-balaio-cientifico.html) · [Previous candidate v0.2.0-rc.18](https://github.com/erickfaria/balaio-theme/releases/tag/v0.2.0-rc.18)

**GitHub Actions is enabled.** Pull requests, pushes to main and version tags validate the theme and build downloadable XML, install ZIP, checksums and preview artifacts. Local checks remain available. [Maintenance policy](https://github.com/erickfaria/balaio-theme/blob/main/MAINTAINERS.md).

## Choose your language

| Interface | Template |
| --- | --- |
| Brazilian Portuguese | [theme/balaio.xml](theme/balaio.xml) |
| English | [theme/balaio.en.xml](theme/balaio.en.xml) |

Set your Blogger blog language to match your chosen interface. Post content is yours and is not translated by the theme.

## Install on Blogger

No build tools are needed to install the theme.

1. Save the XML for your language using the download links above. No ZIP extraction or build is required.
2. Choose a **test blog** in Blogger. Back up the current theme from **Theme → menu → Back up**.
3. Open **Theme → menu → Edit HTML**. Replace the editor contents with the entire selected XML file, then save.
4. Configure your title, description and language in **Settings**.
5. In **Layout → Pages**, choose the links, labels and order. Use **Menu** for extra links. [Page navigation](docs/en/PAGES.md).
6. Edit **Introduction** (English) or **Apresentação** (Portuguese) to change the opening text. Use **Topics** for labels and **Guides and projects** for a short selection of reference links; this layout has no sidebar.
7. Start with 10 posts per home page under **Settings → Posts**; Blogger may paginate earlier. Check articles, pages, search, pagination and comments on mobile and desktop before moving to your main blog.

**Optional contact form:** create/edit a Contact page and paste the [ready-to-use HTML sample](examples/pages/contact.en.html). Keep `class="balaio-contact-page"` to show the built-in form; no fixed URL or template editing. [Three-step setup](docs/en/CONTACT.md).

[Short Layout setup](docs/en/LAYOUT.md) · [Performance guide](docs/en/PERFORMANCE.md) · [Home-page posts and pagination](docs/en/HOME.md) · [Detailed setup and troubleshooting](docs/en/INSTALLATION.md) · [Customization](docs/en/CUSTOMIZATION.md)

## What is included

- Reading estimates, visible edits, code copying and related links enhance ordinary HTML. Native links, indexes, exercises, SVG diagrams and code remain usable with scripts disabled.

- Two opening cards for the latest home-page posts, followed by an editorial list. When Blogger returns a short page, a small built-in script follows native pagination toward 10 posts, without duplicate entries.
- Responsive layouts for phones, tablets and desktop; optional thumbnails and full-width entries when no image is available.
- Native Blogger search in an icon-only disclosure, label links, pagination, article and static-page layouts. Click/tap the magnifier or press Enter/Space, then Tab to the field; toggle it again to close.
- Basic comment display and a link to add a comment; embedded forms and threaded replies remain pending.
- Editable introduction, native Pages navigation and extra Menu links in the initial HTML.
- Keyboard focus, skip link, contained code/table scrolling and print styles.
- **Inter** for interface and **Newsreader** for titles and reading, served by Google Fonts with local fallbacks and `display=swap`. Post/page text defaults to 24px with a 1.75 line height. Both fonts use SIL OFL 1.1; their licenses remain separate from MIT.
- Native search and pagination work without theme JavaScript. The short-home continuation uses original MIT code. The core checks and packaging use the Python standard library. The browser matrix uses Playwright and axe-core in CI.

Native color/font controls are included in the candidate; live Designer verification remains pending. A logo image and a dedicated 404 layout are not implemented yet. The preview is a visual fixture using real theme CSS; it does not compile Blogger expressions.

## Develop locally

Requires Python 3.10+; `make` is optional. Node.js 22+ runs JavaScript syntax and continuation startup checks; they are skipped locally without Node. CI includes Node. Installation needs neither Python nor Node.

```sh
python3 scripts/validate_docs.py
python3 scripts/build_locales.py --check
python3 scripts/validate_theme.py
python3 -m unittest discover -s tests -v
python3 scripts/build_preview.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory preview
```

Open `http://127.0.0.1:8765`. Stop the server with Ctrl+C. With Make installed, use `make check` and `make serve`. After editing the Portuguese source, run `make locales` or `python3 scripts/build_locales.py` to regenerate the English XML.

## Repository guide

| Path | Purpose |
| --- | --- |
| `theme/` | Installable XML templates; Portuguese is the source for the English variant |
| `examples/` | Editable post body samples in English and Portuguese |
| `scripts/` | Locale generation, XML validation and local preview |
| `tests/` | Validator regression checks |
| `docs/` / `docs/en/` | Portuguese / English guides and project notes |
| `licenses/` | Original font license notices |
| `.github/` | CI, issue and pull request templates |
| `preview/` | Generated local files, excluded from Git |

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Design](docs/en/DESIGN.md) · [Roadmap](docs/en/ROADMAP.md) · [Validation](docs/en/VALIDATION.md) · [Credits and third-party licenses](docs/en/PROVENANCE.md)

Backups, credentials and private blog content are excluded from distribution. Fonts keep their OFL licenses; your posts and images keep their own rights. The GitHub workflow validates templates, translations and preview generation; a green check does not confirm a successful Blogger import.

## SEO and AI discovery

The theme preserves Blogger metadata and adds visible-content article microdata. Follow the [SEO setup and audit guide](docs/en/SEO.md) to configure search descriptions, indexing and crawler access. Includes a dependency-free HTML auditor; rankings and AI citations are not guaranteed.

## Frequently asked questions

**Is this Blogger template really free?** Yes. MIT permits personal and commercial use, modification and redistribution with license notices preserved. No purchase or visible attribution is required.

**Can I change colors and layout?** Yes. Start with Layout gadgets and the native color/font controls. Reading width remains an advanced CSS option. [Customization guide](docs/en/CUSTOMIZATION.md).

**Is it built for SEO?** It provides native Blogger metadata, semantic headings, ordinary crawlable links and article microdata. The [search guide](docs/en/SEO.md) covers Google, Bing, DuckDuckGo, SearXNG and AI discovery. Published indexing and compatibility still need verification.

**How do I write responsive posts?** Use the [post guide and editable HTML sample](docs/en/POSTS.md). Titles, summaries, tables, images and video stay within the reading layout without requiring scripts in your posts.

## Basic pages

[About, Contact and Privacy samples](docs/en/PAGES.md): About/Privacy use Lorem ipsum; Contact includes a simple opt-in for the native form. [Contact setup](docs/en/CONTACT.md). XML does not create pages or replace their content. Original code is MIT; Inter/Newsreader are SIL OFL.

## Contribute through pull requests

Public forks and contributions are welcome. Contributor changes to `main` require CI and maintainer review; only `@erickfaria` integrates changes. See the [maintenance policy](https://github.com/erickfaria/balaio-theme/blob/main/MAINTAINERS.md) and [contribution guide](CONTRIBUTING.md).

## Reference content

The theme includes an optional **Guides and projects** strip, native header topic disclosure, a long-guide sample and an author byline with an optional profile photo. No extra JavaScript. [Proposal, setup and validation limits](docs/en/REFERENCE.md). A fresh Blogger import and profile-field availability still need confirmation.

### Web library and reference materials

[Models and automation](docs/en/MATERIALS.md) for handbooks, chapters, studies and documentation: ordinary HTML, navigation without extra scripts and sample Markdown metadata. Publishing belongs to the owner’s generator; the theme handles presentation.

## Google Analytics

Optional native integration: configure your `G-…` ID in Blogger after installing the updated XML. Without an ID, the theme does not call Analytics. [Setup and verification](docs/en/ANALYTICS.md).
