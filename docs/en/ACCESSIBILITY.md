# Accessibility for authors and maintainers

[Português](../ACCESSIBILITY.md) · [English](ACCESSIBILITY.md) · [Editorial examples](EDITORIAL.md)

[WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) is the target. Automated checks cover only a subset. The published page combines Blogger widgets, the template and author content.

## Author checklist

- Use the post title as the only H1. Start sections at H2, then H3. Give every section link a unique target and a meaningful name.
- Write alt text that conveys the purpose of each informative image. Leave decorative images empty. Give graphics accessible names and descriptions. Provide a table or equivalent explanation for complex figures. Avoid color-only distinctions.
- Give data tables a caption, row/column headings and scope. Add `tabindex="0"` to wide tables and preformatted blocks to support keyboard scrolling without JavaScript. Avoid fixed widths, inline font overrides and nested scrolling regions.
- Use meaningful link labels, media captions and transcripts. Supply iframe titles. Keep native disclosures and name each summary. Expand sections you want to print before opening print preview.
- Check custom colors for at least 4.5:1 contrast on normal text, 3:1 for large text and relevant controls. Check target sizes of at least 24 × 24 CSS pixels or applicable spacing exceptions.

## Manual release check

Tab from the skip link through search, Topics, post links, notes, solutions, Copy and related reading. Test Enter, Space, reverse Tab and visible, unobscured focus. Check reduced motion, 200% zoom and reflow at 320 CSS pixels. Only genuinely two-dimensional content should need local scrolling. Read the page with a screen reader, including copy feedback, dates and navigation landmarks. Repeat with scripts blocked, broken images and a long title. Confirm the contact widget's own JavaScript requirement separately.

[Validation record](VALIDATION.md) · [SVG coordinate systems](https://www.w3.org/TR/SVG2/coords.html)
