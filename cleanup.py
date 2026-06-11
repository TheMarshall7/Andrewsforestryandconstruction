#!/usr/bin/env python3
"""Final cleanup pass across all site HTML files."""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_DIRS = ["about", "contact", "blog", "services", "areas"]
SITE_FILES = ["index.html"]

FOOTER_DESC_OLD = "Serving Douglas and the Ottawa Valley. Specialists in building envelope, balcony, masonry, and underground garage restoration for commercial clients, condo corporations, and municipal institutions."
FOOTER_DESC_NEW = "Pine and cedar lumber, custom sawmilling, excavation, and construction serving Douglas and the Ottawa Valley. Family-owned and locally milled."

REPLACEMENTS = [
    (FOOTER_DESC_OLD, FOOTER_DESC_NEW),
    ("Ottawa Valley Forestry & Construction · Scarborough, Ontario, Canada", "Ottawa Valley Forestry & Construction · Douglas, Ontario, Canada"),
    ("Decora Restoration Blog", "Andrews Forestry Blog"),
    ("Educational Restoration Guides | Decora", "Lumber & Forestry Guides"),
    ('content="Educational building envelope, balcony, masonry, and parking garage restoration guides from Toronto\'s expert restoration contractor. Call 613-433-6644."',
     'content="Lumber guides, sawmilling tips, and forestry insights from Andrews Forestry & Construction in Douglas, ON. Call 613-433-6644."'),
    ('content="forestry and construction blog Toronto, balcony repair guides, masonry restoration tips"',
     'content="lumber blog Ottawa Valley, pine cedar guides, custom sawmilling tips"'),
    ('content="licensed restoration contractor Toronto, forestry and construction reviews Toronto, contact forestry and construction Toronto"',
     'content="lumber Douglas ON, forestry contractor Ottawa Valley, contact Andrews Forestry"'),
    ('content="forestry and construction company Toronto, best forestry and construction contractor GTA, licensed restoration contractor Toronto, insured building contractor Toronto"',
     'content="forestry company Douglas ON, lumber contractor Ottawa Valley, sawmilling Renfrew County"'),
    ("Expert insights, technical guides, and preventative maintenance strategies for multi-residential and commercial properties.",
     "Expert guides on pine and cedar lumber, custom sawmilling, and forestry for Ottawa Valley property owners."),
    ("/services/building-envelope/", "/services/pine-lumber/"),
    ("/services/balcony-restoration/", "/services/cedar-lumber/"),
    ("/services/masonry-repair/", "/services/custom-sawmilling/"),
    ("/services/parking-garage-restoration/", "/services/excavation/"),
    ("/services/maintenance-programs/", "/services/construction/"),
    ("Building Envelope", "Pine Lumber"),
    ("Balcony Restoration", "Cedar Lumber"),
    ("Masonry Repair", "Custom Sawmilling"),
    ("Parking Garage", "Excavation"),
    ("Maintenance Programs", "Construction"),
    ("url('/RESTORTATION/images/cracked_concrete.png')", "linear-gradient(135deg, #1a3d22, #2f6b3a)"),
    ("url('/RESTORTATION/images/hero.png')", "linear-gradient(135deg, #1a3d22, #2f6b3a)"),
    ("© 2025 Andrews", "© 2026 Andrews"),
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
    # Remove any remaining GHL/chat widgets
    content = re.sub(r'<!-- START GHL EMBED -->.*?<!-- END GHL EMBED -->', '', content, flags=re.DOTALL)
    content = re.sub(r'<iframe[^>]*leadconnectorhq[^>]*>.*?</iframe>', '', content, flags=re.DOTALL)
    content = re.sub(r'<script src="https://link\.msgsndr\.com[^"]*"></script>\s*', '', content)
    content = re.sub(r'<!-- Chat Widget -->.*?</script>\s*', '', content, flags=re.DOTALL)
    content = re.sub(r'<script src="https://widgets\.leadconnectorhq\.com[^"]*"[^>]*></script>\s*', '', content)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Cleaned: {path}")

print("Cleanup complete.")
