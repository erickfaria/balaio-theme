# Add AdSense to Balaio

[Português](../ADSENSE.md) · [English](ADSENSE.md)

Balaio places responsive display units from your AdSense account. Connect your blog and complete the site review in **Blogger → Earnings** or AdSense. Use AdSense’s **Privacy & messaging** to configure consent for your audience. Confirm the site status and any ads.txt instructions before measuring delivery. [Blogger setup](https://support.google.com/blogger/answer/1269077?hl=en) · [Google consent requirements](https://support.google.com/adsense/answer/13554116?hl=en)

1. In AdSense, open **Ads → By ad unit** and create responsive **Display ads** units for the positions you want. Copy the values of `data-ad-client` and `data-ad-slot` from the generated code.
2. In **Blogger → Theme → Edit HTML**, search for `adsensePublisher`. Put your `ca-pub-…` ID between the double quotes in `value='""'`. Fill the slot settings the same way, keeping the surrounding quotes. Each unused slot stays empty. The theme adds the AdSense script, so use only the IDs from the generated code.
3. Turn off Auto ads for this site if using Balaio's placements. Remove any older manually installed AdSense loader. Review the blog on desktop and mobile using real URLs. Allow time for AdSense to serve ads. Never click your own ads.

| Setting | Position |
| --- | --- |
| `adsenseHomeSlot` | After the fifth post when a sixth post is available, including after home continuation. |
| `adsenseStartSlot` | After the byline and before the text on posts with at least 400 prose words. |
| `adsenseMiddleSlot` | Near the middle of posts with at least 700 prose words, between adjacent standalone paragraphs with room on both sides. |
| `adsenseEndSlot` | After the body on posts with at least 180 prose words. |

Units are visually separated with the **Advertisements** label. An article with wrapped paragraphs can still use the start and end units. It needs adjacent top-level HTML paragraphs for the middle unit. To skip a particular post, add `class="balaio-no-ads"` to an element in its body using the HTML editor. Clear the publisher ID to disable all four positions.

The theme requests slots as readers approach them and reserves space to reduce layout shifts. Ad delivery and consent depend on your Google setup. Keep the visible editorial content more prominent than ads. [Placement policies](https://support.google.com/adsense/answer/1346295?hl=en)
