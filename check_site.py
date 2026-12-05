"""Small checks for a buildless portfolio. Run with Python 3 after build_portfolio.py."""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
SITE_PREFIX = "/data-design-portfolio/"   # GitHub Pages path; used by 404.html


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.duplicate_ids, self.links, self.images = set(), set(), [], []
        self.h1 = self.main = 0
        self.lang = self.viewport = self.og_image = self.icon = False
        self.aria_references, self.levels = [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.duplicate_ids.add(a["id"])
            self.ids.add(a["id"])
        for attribute in ("aria-labelledby", "aria-describedby"):
            for target in a.get(attribute, "").split():
                self.aria_references.append((attribute, target))
        if tag == "a":
            self.links.append(a.get("href", ""))
        if tag in ("img", "source"):
            self.images.append(a.get("src") or a.get("srcset", ""))
        if re.fullmatch(r"h[1-6]", tag):
            self.levels.append(int(tag[1]))
        if tag == "h1":
            self.h1 += 1
        if tag == "main":
            self.main += 1
        if tag == "html":
            self.lang = bool(a.get("lang"))
        if tag == "meta" and a.get("name") == "viewport":
            self.viewport = True
        if tag == "meta" and a.get("property") == "og:image":
            self.og_image = True
        if tag == "link" and "icon" in a.get("rel", ""):
            self.icon = True


def local(path):
    """Map a link path to a file in this folder, allowing the GitHub Pages prefix."""
    if path.startswith(SITE_PREFIX):
        path = path[len(SITE_PREFIX):]
    return path.lstrip("/") or "index.html"


texts = {p.name: p.read_text() for p in ROOT.glob("*.html")}
pages = {name: Page(text) for name, text in texts.items()}
errors = []

for name, page in pages.items():
    for attribute, target in page.aria_references:
        if target not in page.ids:
            errors.append(f"{name}: {attribute} references missing id {target}")
    for duplicate in sorted(page.duplicate_ids):
        errors.append(f"{name}: duplicate id {duplicate}")
    if not (page.h1 == 1 and page.main == 1 and page.lang and page.viewport):
        errors.append(f"{name}: page structure")
    if not (page.og_image and page.icon):
        errors.append(f"{name}: missing link-preview image or favicon")
    for prev, cur in zip(page.levels, page.levels[1:]):
        if cur > prev + 1:
            errors.append(f"{name}: heading level jumps from h{prev} to h{cur}")
            break
    for src in page.images:
        u = urlsplit(src)
        if not u.scheme and not u.netloc and not (ROOT / local(u.path)).is_file():
            errors.append(f"{name}: missing image {src}")
    for href in page.links:
        u = urlsplit(href)
        if u.scheme or u.netloc:
            continue
        target = local(u.path) if u.path else name
        if not (ROOT / target).is_file():
            errors.append(f"{name}: missing {href}")
        if u.fragment and target in pages and u.fragment not in pages[target].ids:
            errors.append(f"{name}: missing anchor {href}")

# Things that must never be published here.
everything = "\n".join(texts.values()) + (ROOT / "build_portfolio.py").read_text()
for pattern, why in [
    (r"tel:|\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b", "a phone number"),
    (r"TS/SCI", "clearance details"),
    (r"\b(Luffy|Tanjiro|Vegeta|Sailor Moon|Kakashi|Naruto)\b", "third-party character names"),
]:
    if re.search(pattern, everything):
        errors.append(f"Published pages include {why}")


def luminance(color):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in rgb]
    return sum(a * b for a, b in zip(v, (.2126, .7152, .0722)))


PAIRS = [  # text color, background, where it is used
    ("#17191c", "#f6f3ed", "body text"), ("#33383e", "#f6f3ed", "lead and subheads"),
    ("#575c63", "#f6f3ed", "labels and captions"), ("#575c63", "#fffdf9", "captions on frames"),
    ("#0b6b5e", "#f6f3ed", "signal labels and focus"), ("#f6f3ed", "#17191c", "dark button"),
    ("#ffffff", "#0b6b5e", "button hover, note markers"), ("#f3f1ec", "#17191c", "contact heading"),
    ("#c4c8c6", "#17191c", "contact text"), ("#11221e", "#a8e0d0", "contact button"),
    ("#201e30", "#ffffff", "dashboard replica text"), ("#605f71", "#ffffff", "dashboard replica notes"),
    ("#92344e", "#ffffff", "zero results"), ("#6544be", "#ffffff", "matched-touch note"),
    ("#24313a", "#ffffff", "wireframe text"), ("#4a555c", "#ffffff", "wireframe input"),
    ("#7a3a0b", "#f6e2d2", "overdue pill"), ("#6e330a", "#fbe9d7", "warning notice"),
    ("#1d5531", "#dff0e4", "ready notice"), ("#ffffff", "#24313a", "selected tab"),
    ("#33383e", "#ece7de", "inline code"),
]
for fg, bg, where in PAIRS:
    light, dark = sorted((luminance(fg), luminance(bg)), reverse=True)
    ratio = (light + .05) / (dark + .05)
    print(f"{fg} on {bg}: {ratio:.2f}:1  ({where})")
    if ratio < 4.5:
        errors.append(f"Contrast below 4.5:1: {fg} on {bg} ({where})")

if errors:
    raise SystemExit("\n".join(errors))
print(f"Passed: {len(pages)} pages. Links, anchors, images, structure, heading order, previews, "
      f"publishing guards, and {len(PAIRS)} contrast pairs.")
