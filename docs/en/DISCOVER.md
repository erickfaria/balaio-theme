# Google Discover and cover images

[Português](../DISCOVER.md) · [English](DISCOVER.md) · [SEO](SEO.md)

An indexed page that meets Google's policies can be eligible. No tag, format or test guarantees inclusion, ranking or traffic. Start with an accurate headline, a useful original article, clear authorship and a picture that helps readers understand it.

## Publish a cover

1. Choose an accessible HTTPS image that belongs to the article. Prefer a high-quality landscape composition, at least 1200 pixels wide, over 300,000 pixels in total and ideally 16:9. A 1280 × 720 original qualifies by size. Keep the subject clear near the center. Skip logos, text-heavy banners and artificially enlarged files.
2. Make it the first useful image in the body. Replace the sample URL, description, caption and dimensions. Use the actual file dimensions. The theme never injects another hero above the text.
3. Inspect the original HTML for the chosen image and canonical. Check the result on mobile, inspect the URL in Search Console and test an actual share. Google and social networks may cache, crop or select another image.

```html
<figure>
  <img src="https://example.org/slope.webp" width="1280" height="720"
       alt="The slope rises sharply after the sixth observation."
       decoding="async">
  <figcaption>Figure 1. The second half of the series.</figcaption>
</figure>
```

Keep the likely largest above-the-fold image eager. Add `loading="lazy"` to secondary images below the fold. Use `fetchpriority="high"` only for a measured LCP candidate. Blogger owns the post HTML and may rewrite URLs or dimensions. The theme cannot infer an image's resolution, license or meaning.

## How selection works

- The native head supplies Open Graph imagery when recognized. Articles can reference the resolved image in Microdata. A raster cover can request a large Twitter card. A video thumbnail or an SVG may receive less consistent platform support. Verify that the original is public, relevant and large enough.
- Highlights, search, archive and label cards use the first image URL or native thumbnail. The browser can choose 320w or 640w when Blogger returns distinct derivatives. Frames use `scale-down` and preserve the graphic. A small source can leave margins. On third-party hosts a full original may be transferred. Optimize it before uploading.
- No image is required. Text takes the full card width when Blogger returns neither URL. A missing or blocked file at a supplied URL is a separate publishing error.
- Inline SVG works as an opening illustration. It lacks a standalone image URL. An external SVG in `img src` is eligible for Google Images but may be ignored by a messaging app. Prefer an editorial WebP, JPEG or PNG when sharing matters. [SVG example](EDITORIAL.md).
- Public article templates add `max-image-preview:large`. They never force indexing or following links. Native robots and HTTP headers still apply. Google uses the most restrictive applicable directive. If smaller previews are intentional, remove the single tag as described in [Customization](CUSTOMIZATION.md).

[Google Discover guidance](https://developers.google.com/search/docs/appearance/google-discover) · [Google Images](https://developers.google.com/search/docs/appearance/google-images) · [Robots directives](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
