#!/usr/bin/env python3
"""Update site typography to match Andrews logo style."""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_DIRS = ["about", "contact", "blog", "services", "areas"]
SITE_FILES = ["index.html"]

OLD_FONT_LINK = (
    "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400"
    "&family=DM+Sans:wght@300;400;500&display=swap"
)
NEW_FONT_LINK = (
    "https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700"
    "&family=Roboto+Slab:wght@400;500;600;700"
    "&family=Roboto+Condensed:wght@700&display=swap"
)

FONT_CSS_BLOCK = """
/* LOGO-MATCHED TYPOGRAPHY */
:root {
  --font-sans: 'Montserrat', sans-serif;
  --font-slab: 'Roboto Slab', serif;
  --font-condensed: 'Roboto Condensed', sans-serif;
  --logo-tan: #c5a059;
  --logo-charcoal: #333333;
}
"""

NAV_LOGO_CSS = """
.nav-logo-img{display:block;height:52px;width:auto;max-width:min(220px, 55vw);object-fit:contain}
nav.scrolled .nav-logo-img{height:46px}
@media(max-width:600px){.nav-logo-img{height:44px}}
@media(max-width:380px){.nav-logo-img{height:40px}}
"""

OLD_NAV = """      <a href="/" class="nav-logo" aria-label="Andrews Forestry & Construction home">
        <span class="nav-logo-main">ANDREWS</span>
        <span class="nav-logo-sub">Forestry & Construction</span>
      </a>"""

NEW_NAV = """      <a href="/" class="nav-logo" aria-label="Andrews Forestry & Construction home">
        <img src="/assets/logo.png" alt="Andrews' Forestry & Construction" class="nav-logo-img" width="220" height="52">
      </a>"""

REPLACEMENTS = [
    (OLD_FONT_LINK, NEW_FONT_LINK),
    ("'DM Sans', sans-serif", "var(--font-sans)"),
    ("'DM Sans',sans-serif", "var(--font-sans)"),
    ("'Cormorant Garamond', serif", "var(--font-slab)"),
    ("'Cormorant Garamond',serif", "var(--font-slab)"),
    ("'Outfit', sans-serif", "var(--font-slab)"),
    ("'Outfit',sans-serif", "var(--font-slab)"),
    ("font-family:'Cormorant Garamond',serif", "font-family:var(--font-slab)"),
    ("font-family: 'Cormorant Garamond', serif", "font-family: var(--font-slab)"),
    ("font-family:'DM Sans',sans-serif", "font-family:var(--font-sans)"),
    ("font-family: 'DM Sans', sans-serif", "font-family: var(--font-sans)"),
    (OLD_NAV, NEW_NAV),
    (
        "font-family:'Cormorant Garamond',serif;font-size:1.6rem;font-weight:300;letter-spacing:0.08em",
        "font-family:var(--font-sans);font-size:1.4rem;font-weight:700;letter-spacing:0.04em",
    ),
    (
        "font-family: 'Cormorant Garamond', serif; font-size: 1.4rem",
        "font-family: var(--font-slab); font-size: 1.4rem; font-weight: 600",
    ),
    (
        "font-family: 'Cormorant Garamond', serif; font-size: 1.6rem",
        "font-family: var(--font-slab); font-size: 1.6rem; font-weight: 600",
    ),
]

STYLE_PATCHES = [
    (
        ":root {\n  --gold:",
        FONT_CSS_BLOCK + ":root {\n  --gold:",
    ),
    (
        ".display{font-family:var(--font-slab);font-weight:300;line-height:1.1;letter-spacing:-0.02em}",
        ".display{font-family:var(--font-slab);font-weight:600;line-height:1.15;letter-spacing:0.01em}",
    ),
    (
        ".overline{font-size:0.7rem;letter-spacing:0.25em;text-transform:uppercase;color:var(--gold);font-weight:500}",
        ".overline{font-family:var(--font-condensed);font-size:0.72rem;letter-spacing:0.18em;text-transform:uppercase;color:var(--gold);font-weight:700}",
    ),
    (
        ".nav-logo-main{font-family:var(--font-slab);font-size:1.4rem;font-weight:400;letter-spacing:0.08em;color:#ffffff;line-height:1}",
        ".nav-logo-main{font-family:var(--font-sans);font-size:1.35rem;font-weight:600;letter-spacing:0.02em;color:#ffffff;line-height:1}",
    ),
    (
        ".nav-logo-sub{font-size:0.6rem;letter-spacing:0.3em;text-transform:uppercase;color:var(--gold);margin-top:3px}",
        ".nav-logo-sub{font-family:var(--font-slab);font-size:0.58rem;font-weight:700;letter-spacing:0.14em;text-transform:uppercase;color:var(--gold);margin-top:4px}",
    ),
    (
        ".stat-number{font-family:var(--font-slab);font-size:2.5rem;font-weight:300;",
        ".stat-number{font-family:var(--font-slab);font-size:2.5rem;font-weight:600;",
    ),
    (
        ".service-title{font-family:var(--font-slab);font-size:1.6rem;font-weight:400;",
        ".service-title{font-family:var(--font-slab);font-size:1.5rem;font-weight:600;",
    ),
    (
        "#final-cta::before{content:'ANDREWS';position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);font-family:var(--font-slab);font-size:clamp(6rem,18vw,18rem);font-weight:300;",
        "#final-cta::before{content:'ANDREWS';position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);font-family:var(--font-sans);font-size:clamp(6rem,18vw,18rem);font-weight:700;",
    ),
    (
        "nav.scrolled .nav-logo-main{color:#ffffff}",
        "nav.scrolled .nav-logo-main{color:#ffffff}\n" + NAV_LOGO_CSS.strip(),
    ),
]


def collect_files():
    files = []
    for f in SITE_FILES:
        p = os.path.join(ROOT, f)
        if os.path.isfile(p):
            files.append(p)
    for d in SITE_DIRS:
        for dirpath, _, filenames in os.walk(os.path.join(ROOT, d)):
            for fn in filenames:
                if fn.endswith(".html"):
                    files.append(os.path.join(dirpath, fn))
    return files


for path in collect_files():
    with open(path, encoding="utf-8") as f:
        content = f.read()

    for old, new in REPLACEMENTS:
        content = content.replace(old, new)

    for old, new in STYLE_PATCHES:
        if old in content:
            content = content.replace(old, new, 1)

    # Ensure nav logo CSS exists even if scrolled rule pattern differed
    if ".nav-logo-img{" not in content and "</style>" in content:
        content = content.replace("</style>", NAV_LOGO_CSS + "\n</style>", 1)

    # Footer brand text
    content = content.replace(
        '<span style="font-family:var(--font-sans);font-size:1.4rem;font-weight:700;letter-spacing:0.04em">ANDREWS</span>',
        '<img src="/assets/logo.png" alt="Andrews\' Forestry & Construction" style="height:56px;width:auto;display:block;margin-bottom:0.5rem">',
    )
    content = content.replace(
        '<span style="font-size:0.6rem;letter-spacing:0.25em;text-transform:uppercase;color:var(--gold);display:block;margin-top:2px">Forestry & Construction</span>',
        "",
    )

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Updated fonts: {path}")

print("Font update complete.")
