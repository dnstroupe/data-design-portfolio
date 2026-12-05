# What was checked

Checked on December 5, 2026, after the redesign.

## Automated

`python3 check_site.py` passed for all nine pages: internal links and anchors, images, one `h1` and one `main` per page, language and viewport, heading order, favicon and link-preview tags, 21 text and background color pairs at 4.5:1 or better, and guards against publishing a phone number, clearance details, or third-party character names.

## In a browser (headless Chrome, rendered locally)

- No horizontal page overflow on any of the nine pages at 320, 375, 768, 834, 1024, and 1440 CSS pixels. The old 720–885 px overflow in the professional cards is gone.
- Rendered text contrast measured on seven pages at 1440 and 375 px: no text below 4.5:1 (3:1 for large text).
- Heading levels never skip on any page.
- Self-hosted fonts load on every page.
- Keyboard: the skip link appears first, then the header links and calls to action in reading order, each with a visible 3 px focus outline.
- Standalone links are at least 24 px tall.
- On phones, Stillroom shows its phone screenshot instead of a shrunken desktop one, and the After the Search comparison is real text that reflows.

## Not checked yet

Screen readers, real phones and tablets, Safari and Firefox, browser zoom at 200 and 400 percent, and a visitor's first impression. See [ACCESSIBILITY.md](ACCESSIBILITY.md) and [ROADMAP.md](ROADMAP.md).
