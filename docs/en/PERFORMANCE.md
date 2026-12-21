# Performance and a clean Blogger theme

[English](PERFORMANCE.md) · [Português](../PERFORMANCE.md)

The current theme uses native navigation, open Inter and Newsreader fonts, and 24px body text. Blogger calls its Analytics integration when an ID is configured in Settings. [Analytics](ANALYTICS.md) · [Validation](VALIDATION.md).

## 0.3.0 compared with rc.1

Local gzip sizes in bytes from `python3 scripts/compare_weight.py f3b9e81`. The Portuguese XML went from 13,690 to 13,271, CSS from 4,949 to 5,051, home continuation from 2,398 to 2,008, related reading from 1,277 to 1,028 and reading tools from 1,249 to 1,247. The XML already includes these components.

The public rc.1 home list contained eight WebP thumbnails totaling 552,108 bytes when fetched individually. The stable text list omits these images. Actual transfer depends on scrolling, device and cache. This comparison does not measure Core Web Vitals.

## 0.3.0-rc.1 cost and targets

Run `python3 scripts/compare_weight.py 626ab4d` in a clone with that commit. Values are raw / gzip bytes for the Portuguese XML and isolated source blocks. XML includes the blocks and is compiled by Blogger. Do not add the rows or interpret these as transferred page sizes.

| Component / Componente | rc.18 | 0.3.0-rc.1 |
| --- | ---: | ---: |
| XML | 41289 / 10254 | 56469 / 13690 |
| CSS | 17515 / 4250 | 20545 / 4949 |
| home-continuation | 7145 / 2398 | 7145 / 2398 |
| reading-tools | 0 / 0 | 2960 / 1249 |
| related-posts | 0 / 0 | 3080 / 1277 |

CSS adds 699 gzip bytes. The homepage receives neither new script. Posts receive reading tools, and labeled posts without a recognized manual series can receive the related script. Static pages receive the reading tools only for preformatted blocks or tables. The related list requests one native page only on expansion. It can load up to three lazy thumbnails. No new font or tracker is required.

Target [Core Web Vitals](https://web.dev/articles/vitals) at the 75th percentile separately for mobile and desktop. LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1. Compare equivalent URLs, settings, content and date ranges in Search Console or CrUX when sufficient samples exist. Measure image bytes on the published site. Local gzip comparisons establish no field outcome.

## How the theme limits work

- One Google Fonts stylesheet and two preconnections, with `display=swap` and device fallbacks. Inter keeps weights 400–750. Newsreader keeps weights 400–700 and pins optical size to 24 for a smaller WOFF2 file. [Licenses](PROVENANCE.md).
- Two HTML highlights and native pagination. A nonempty home below the target with an older-posts link can include the continuation script. It waits for the initial HTML and requests up to four pages at low priority by default. [Home settings](HOME.md).
- Inert template parsing; the theme reads only the response’s Blog1 widget and rebuilds entries with text and links. Fetched scripts, event handlers and styles are never inserted into the active document. Native pagination remains on failure.
- Decorative thumbnails have reserved frames and asynchronous decoding. Only the first card requests eager loading. When Blogger offers two distinct sizes, the browser chooses between 320w and 640w. The original URL remains the fallback. Entries without thumbnails remain readable.
- Page-specific titles, Blogger canonical and metadata, with visible-content microdata. No special crawler scripts or duplicated metadata.
- The legacy sidebar section is reserved for the Layout editor so widgets have a place during migration. Check the editor and public HTML after importing the XML.

Check a short homepage and native pagination after importing the theme. Measure load on a mobile connection to assess the effects of scheduling and the priority hint.

## Earlier measurements

On October 11, 2026 official font responses measured 13,667 → 3,772 decoded CSS bytes using variable ranges. Both referenced the same ten font-file URLs: less stylesheet CSS, without proof of fewer font downloads. Responses vary with browser and cache.

The inspected rc.3 home HTML measured 37,049 decoded bytes (9,744 gzip). One article measured 44,477 bytes (11,048 gzip), including 10,086 bytes of hidden sidebar. Native Blogger widget CSS/JavaScript measured 36,892/152,070 decoded bytes and remains enabled. These are not Lighthouse scores, Core Web Vitals or proof of better rankings. No production speed comparison was performed with this recovery.

## Keep your installation fast

1. Set the home count in Blogger according to how many posts readers need. Set `homePageLimit` to 0 in the XML to use only native pagination. [Home settings](HOME.md).
2. Check inherited optional gadgets in the Layout editor after installing the theme.
3. Resize/compress images before upload; include dimensions and descriptive alt text. Keep initial article images eager; use lazy loading for later images. [Browser image loading](https://web.dev/articles/browser-level-image-lazy-loading).
4. Avoid fixed widths and excessive post styles/scripts. Use the [post sample](POSTS.md) and a native jump break after long introductions.
5. For device fonts, remove the three Google Fonts links from the XML head. Preserve OFL notices when self-hosting fonts. [Licenses](PROVENANCE.md).
6. Fill blog and post search descriptions. The theme uses native metadata rather than inventing summaries. [SEO](SEO.md).

## Verify on the public blog

After import, check two highlights plus the list below, correct pagination, an article, a static page, search, mobile layout, no horizontal overflow and no console errors. Test a slow connection and disabled JavaScript. Use actual PageSpeed Insights/Search Console observations for speed and indexing; content, images, ads, gadgets and the platform affect results.

`make check` validates XML, locales, documentation and code. `make preview` generates visual/continuation cases, including a home starting with only two posts. The preview does not compile Blogger XML. Actions runs checks and creates artifacts identified by commit.

## Native navigation

The Pages and Menu gadgets render their links in HTML. The theme makes no page-feed requests. [Menu configuration](PAGES.md).

## Optional contact — rc.13

The native widget is declared only for static pages, in its own section. A content marker activates presentation through CSS `:has()`, without URL detection, added JavaScript, feed requests or another library. Form markup also exists, hidden, on other static pages; it is not rendered on home or posts. Delivery depends on Blogger’s native runtime, which the theme does not copy or replace. [Setup](CONTACT.md).
