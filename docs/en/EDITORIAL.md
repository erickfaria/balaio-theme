# Technical writing with Balaio

[Português](../EDITORIAL.md) · [English](EDITORIAL.md) · [Complete HTML fragment](../../examples/editorial.en.html)

Paste only the desired fragments into the post's HTML editor. Replace sample data, relative links and credits. Use unique IDs when repeating fragments. The editor may alter markup when switching modes. Check the saved source and the public page.

Use native `<details><summary>In this post</summary>…</details>` for a collapsible index. The theme draws a chevron that follows the open state. Leave arrows out of the summary text. Search keeps its magnifier. With JavaScript enabled, **Copy** copies the code and reports the result.

## Diagrams and figures

A figure can come first. Give diagrams a viewBox and proportional dimensions. The theme limits standalone SVGs and figure children to the column. For a wrapper, add `class="balaio-diagram"` to the outer SVG. Internal colors, label sizes and icon styles belong to the author. Only paste trusted, reviewed static SVG without scripts or event handlers.

```html
<figure>
  <svg viewBox="0 0 480 160" width="480" height="160" role="img"
       aria-labelledby="chart-title" aria-describedby="chart-desc">
    <title id="chart-title">Observed trend</title>
    <desc id="chart-desc">The series rises from left to right.</desc>
    <path d="M10 145 L470 15" stroke="#22614c" stroke-width="5"/>
  </svg>
  <figcaption>Direction of change. The data table follows.</figcaption>
</figure>
```

For a simple drawing, a short `aria-label` can name the graphic. Supply a text equivalent for complex maps or charts. External SVGs use `img` with alt text. [Covers and image eligibility](DISCOVER.md).

## Code and terminal output

```html
<pre tabindex="0"><code class="language-python">for number in range(2):
    print(number)</code></pre>
<pre class="balaio-output" tabindex="0"><samp>0
1</samp></pre>
```

Place code directly inside `pre`. Use `language-python`, `language-r`, `language-julia`, `language-bash`, `language-sql`, `language-javascript`, `language-html`, `language-xml` or `language-css`. The label can also come from `data-language="R"` on either element. Escape literal angle brackets and ampersands. The language is a text label. No highlighting library runs. Copy needs JavaScript and a secure clipboard context. Select the original text if access fails. Line breaks, indentation and horizontal scrolling work without scripts.

## Optional components

| Purpose | HTML to use |
| --- | --- |
| Information, tip, caution, curiosity | `aside` with `balaio-info`, `balaio-tip`, `balaio-warning` or `balaio-note` and a visible label |
| Exercise and answer | `section.balaio-exercise` with a heading and `details.balaio-solution` with a `summary` |
| Reference, download, book, video | `p.balaio-reference`, `p.balaio-download`, `p.balaio-book`, `p.balaio-video`. Add a citation or meaningful link |
| Index and footnotes | `details.post-toc` or `details.guide-index`, `ol.footnotes` and reciprocal fragment links |
| Chapters | `nav.collection-nav` with the index and links using `rel="prev"` and `rel="next"` |

## Reading and discovery

The estimated time counts whitespace-separated tokens at 200 per minute, including code. An existing `.reading-time` suppresses it. The original timestamp follows Blogger formatting. When ISO dates are available the script displays edits at least 24 hours later. This is a heuristic. Mark significant corrections explicitly with `<p class="balaio-update"><time itemprop="dateModified" datetime="2026-12-04">December 4, 2026</time> …</p>` using the real date. No automatic index or progress bar competes with the text.

On ordinary articles the pager uses adjacent Blogger URLs when provided. Opening Related reading requests one public, same-origin label listing for the first marker, up to six candidates, with a six-second timeout. Up to three distinct links survive, excluding this path and navigation destinations. The label link works without scripts and on failure. Posts containing `collection-nav` or `series-nav` keep their own chapter order. Add one of these classes to older manual navigation. Labels are editorial categories, not a computed relevance score.
