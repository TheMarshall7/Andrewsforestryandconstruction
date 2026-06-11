#!/usr/bin/env python3
"""Rewrite about and contact pages."""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))

NATIVE_CTA = """
      <div class="reveal reveal-delay-1" style="padding:2.5rem;border:1px solid var(--border);background:var(--dark-surface);border-radius:12px;text-align:center;">
        <p class="overline" style="margin-bottom:1rem">Get Started</p>
        <h3 class="display display-sm" style="margin-bottom:1.5rem;color:var(--white);">Request a Quote Today</h3>
        <p style="color:var(--text-secondary);margin-bottom:2rem;line-height:1.7;">Call or email us with your project details.</p>
        <div style="display:flex;flex-direction:column;gap:1rem;align-items:center;">
          <a href="tel:+16134336644" class="btn-primary" style="width:100%;justify-content:center;">Call 613-433-6644</a>
          <a href="mailto:andrewsfc@outlook.com" class="btn-outline" style="width:100%;justify-content:center;">Email andrewsfc@outlook.com</a>
          <a href="https://www.instagram.com/andrewsforestryandconstruction/" target="_blank" rel="noopener noreferrer" class="btn-outline" style="width:100%;justify-content:center;">Follow on Instagram</a>
        </div>
      </div>
"""

ABOUT_CONTENT = """
<!-- ========== PAGE HERO ========== -->
<section id="page-hero" style="padding-top: 10rem; padding-bottom: 5rem; background: var(--near-black); border-bottom: 1px solid var(--border); position: relative; overflow: hidden; color: #ffffff !important;">
  <div class="hero-bg" aria-hidden="true" style="background: linear-gradient(135deg, #1a3d22 0%, #2f6b3a 50%, #1a2e1a 100%); opacity: 1; position: absolute; inset: 0;"></div>
  <div class="container" style="position: relative; z-index: 2;">
    <div style="margin-bottom: 1.5rem;">
      <span class="overline"><a href="/" style="color: var(--gold); text-decoration: none;">Home</a> → <span style="color: var(--white);">About Us</span></span>
    </div>
    <h1 class="display display-md" style="margin-bottom: 1.5rem; color: #ffffff !important;">About Andrews Forestry & Construction</h1>
    <p style="color: rgba(255, 255, 255, 0.85); max-width: 600px; font-size: 1.1rem; line-height: 1.7;">Family-owned lumber, sawmilling, excavation, and construction serving Douglas and the Ottawa Valley.</p>
  </div>
</section>

<!-- ========== PAGE CONTENT ========== -->
<section id="page-content" style="background: #ffffff; padding: 6rem 0; color: #0f172a;">
  <div class="container">
    <div style="display: grid; grid-template-columns: 2fr 1fr; gap: 4rem; align-items: start;">
      <div>
        <h2 class="display display-sm" style="margin-bottom: 1.5rem;">Local Lumber, Honest Work</h2>
        <p style="font-size: 1.05rem; line-height: 1.8; margin-bottom: 1.5rem; color: var(--text-secondary);">
          Andrews Forestry & Construction is a family-owned business based in Douglas, Ontario. We supply pine and cedar lumber, operate a Wood-Mizer sawmill for custom milling, and provide excavation and construction services throughout the Ottawa Valley.
        </p>
        <p style="font-size: 1rem; line-height: 1.8; margin-bottom: 2rem; color: var(--text-secondary);">
          Here at Andrews Forestry & Construction we offer pine and cedar lumber along with excavation services. Located in Douglas, ON, we take pride in milling fresh, quality lumber and delivering it to homeowners, farmers, and contractors across Renfrew County.
        </p>
        <h3 class="display display-sm" style="margin-bottom: 1.25rem; font-size: 1.8rem;">Our Core Principles</h3>
        <ul style="list-style: none; padding: 0; display: flex; flex-direction: column; gap: 1.5rem; margin-bottom: 3rem;">
          <li style="border-left: 3px solid var(--gold); padding-left: 1.5rem;">
            <strong style="display: block; font-size: 1.1rem; margin-bottom: 0.25rem; color: var(--white);">Locally Milled Quality</strong>
            <span style="color: var(--text-secondary);">Our pine and cedar is milled on-site in Douglas — fresher lumber, custom dimensions, and no retail markup.</span>
          </li>
          <li style="border-left: 3px solid var(--gold); padding-left: 1.5rem;">
            <strong style="display: block; font-size: 1.1rem; margin-bottom: 0.25rem; color: var(--white);">Family-Owned Accountability</strong>
            <span style="color: var(--text-secondary);">You deal directly with the people doing the work. Our name is on every delivery and every project.</span>
          </li>
          <li style="border-left: 3px solid var(--gold); padding-left: 1.5rem;">
            <strong style="display: block; font-size: 1.1rem; margin-bottom: 0.25rem; color: var(--white);">Full-Service Forestry & Construction</strong>
            <span style="color: var(--text-secondary);">From land clearing and excavation to lumber milling and building — one contractor for your entire project.</span>
          </li>
        </ul>
        <h3 class="display display-sm" style="margin-bottom: 1.25rem; font-size: 1.8rem;">What We Do</h3>
        <p style="line-height: 1.8; margin-bottom: 1.5rem; color: var(--text-secondary);">
          Our services include pine and cedar lumber supply, custom Wood-Mizer sawmilling, log and lumber delivery, land clearing and excavation, and construction of garages, outbuildings, decks, and fences. Follow us on Instagram @andrewsforestryandconstruction to see our latest projects.
        </p>
      </div>
      <div style="background: var(--dark-surface); padding: 2.5rem; border-radius: 12px; border: 1px solid var(--border);">
        <h4 class="display display-sm" style="font-size: 1.4rem; margin-bottom: 1.25rem; color: var(--white);">Contact Andrews</h4>
        <ul style="list-style: none; padding: 0; display: flex; flex-direction: column; gap: 1rem; font-size: 0.9rem; color: var(--text-secondary);">
          <li><strong style="color:var(--white);">Phone:</strong> <a href="tel:+16134336644" style="color:var(--gold);text-decoration:none;">613-433-6644</a></li>
          <li><strong style="color:var(--white);">Email:</strong> <a href="mailto:andrewsfc@outlook.com" style="color:var(--gold);text-decoration:none;">andrewsfc@outlook.com</a></li>
          <li><strong style="color:var(--white);">Location:</strong> Douglas, ON</li>
          <li><strong style="color:var(--white);">Instagram:</strong> <a href="https://www.instagram.com/andrewsforestryandconstruction/" style="color:var(--gold);text-decoration:none;">@andrewsforestryandconstruction</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>
"""

CONTACT_CONTENT = """
<!-- ========== PAGE HERO ========== -->
<section id="page-hero" style="padding-top: 10rem; padding-bottom: 5rem; background: var(--near-black); border-bottom: 1px solid var(--border); position: relative; overflow: hidden; color: #ffffff !important;">
  <div class="hero-bg" aria-hidden="true" style="background: linear-gradient(135deg, #1a3d22 0%, #2f6b3a 50%, #1a2e1a 100%); opacity: 1; position: absolute; inset: 0;"></div>
  <div class="container" style="position: relative; z-index: 2;">
    <div style="margin-bottom: 1.5rem;">
      <span class="overline"><a href="/" style="color: var(--gold); text-decoration: none;">Home</a> → <span style="color: var(--white);">Contact</span></span>
    </div>
    <h1 class="display display-md" style="margin-bottom: 1.5rem; color: #ffffff !important;">Get In Touch</h1>
    <p style="color: rgba(255, 255, 255, 0.85); max-width: 600px; font-size: 1.1rem; line-height: 1.7;">Request a free quote for lumber, sawmilling, excavation, or construction. Call, email, or message us on Instagram.</p>
  </div>
</section>

<section id="page-content" style="background: #ffffff; padding: 4rem 0; color: #0f172a;">
  <div class="container">
    <p style="font-size: 1.1rem; line-height: 1.8; color: var(--text-secondary); max-width: 800px; margin: 0 auto; text-align: center;">
      Need pine or cedar lumber? Custom sawmilling? Land cleared or a site excavated? Andrews Forestry & Construction serves Douglas and the entire Ottawa Valley. Reach out today for a free quote.
    </p>
  </div>
</section>
"""


def update_page(path, page_hero_and_content, title, description, canonical, schema_extra=""):
    with open(path, encoding="utf-8") as f:
        html = f.read()

    # Update head meta
    html = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html, flags=re.DOTALL)
    html = re.sub(r'<meta name="description"[^>]+>', f'<meta name="description" content="{description}">', html)
    html = re.sub(r'<link rel="canonical"[^>]+>', f'<link rel="canonical" href="{canonical}" />', html)

    if schema_extra:
        html = re.sub(r'<script type="application/ld\+json">.*?</script>', schema_extra, html, flags=re.DOTALL)

    # Replace page hero through page content
    html = re.sub(
        r'<!-- ========== PAGE HERO ========== -->.*?<!-- ========== CONTACT & QUOTE FORM ========== -->',
        page_hero_and_content + '\n<!-- ========== CONTACT & QUOTE FORM ========== -->',
        html,
        flags=re.DOTALL,
    )

    # Update contact section header
    html = html.replace("Request Your Free<br>Site Assessment.", "Request Your Free<br>Quote.")
    html = html.replace("No-obligation site visit", "Free quotes on lumber & excavation")
    html = html.replace("Proposal in 5 days", "Custom sawmilling to your specs")
    html = html.replace("Board-ready docs", "Delivery across the Ottawa Valley")
    html = html.replace("Insured & licensed", "Family-owned in Douglas, ON")
    html = html.replace("Works with engineer", "Pine, cedar & excavation")

    # Fix footer links
    html = html.replace("/services/building-envelope/", "/services/pine-lumber/")
    html = html.replace("/services/balcony-restoration/", "/services/cedar-lumber/")
    html = html.replace("/services/masonry-repair/", "/services/custom-sawmilling/")
    html = html.replace("/services/parking-garage-restoration/", "/services/excavation/")
    html = html.replace("/services/maintenance-programs/", "/services/construction/")
    html = html.replace("Building Envelope", "Pine Lumber")
    html = html.replace("Balcony Restoration", "Cedar Lumber")
    html = html.replace("Masonry Repair", "Custom Sawmilling")
    html = html.replace("Parking Garage", "Excavation")
    html = html.replace("Maintenance Programs", "Construction")
    html = html.replace("Scarborough, Ontario, Canada", "Douglas, Ontario, Canada")
    html = html.replace("© 2025", "© 2026")
    html = html.replace("decorarestoration.com", "andrewsforestryandconstruction.ca")
    html = html.replace("https://andrewsforestryandconstruction.ca", "https://andrewsforestryandconstruction.ca")

    # Replace GHL embed
    html = re.sub(
        r'<!-- START GHL EMBED -->.*?<!-- END GHL EMBED -->',
        NATIVE_CTA.strip(),
        html,
        flags=re.DOTALL,
    )
    html = re.sub(r'<iframe[^>]*leadconnectorhq[^>]*>.*?</iframe>', NATIVE_CTA.strip(), html, flags=re.DOTALL)
    html = re.sub(r'<script src="https://link\.msgsndr\.com[^"]*"></script>\s*', '', html)
    html = re.sub(r'<!-- Chat Widget -->.*?</script>\s*', '', html, flags=re.DOTALL)
    html = re.sub(r'<script src="https://widgets\.leadconnectorhq\.com[^"]*"[^>]*></script>\s*', '', html)

    # Add map to contact page contact info
    if "contact/index.html" in path:
        html = html.replace(
            '<div class="contact-detail">\n            <span class="label">Website</span>',
            '<div class="contact-detail">\n            <span class="label">Instagram</span>\n            <a href="https://www.instagram.com/andrewsforestryandconstruction/" target="_blank" rel="noopener noreferrer">@andrewsforestryandconstruction</a>\n          </div>\n          <div class="contact-detail">\n            <span class="label">Map</span>\n            <a href="https://maps.app.goo.gl/rei7Y73avC3PkpV16" target="_blank" rel="noopener noreferrer">View on Google Maps</a>\n          </div>\n          <div class="contact-detail">\n            <span class="label">Website</span>',
        )
        html = html.replace(
            'Mon – Fri, 7:30am – 5:30pm',
            'Call or email anytime',
        )

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)


about_schema = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "AboutPage",
  "mainEntity": {
    "@type": "LocalBusiness",
    "name": "Andrews Forestry & Construction",
    "telephone": "+1-613-433-6644",
    "email": "andrewsfc@outlook.com",
    "address": {
      "@type": "PostalAddress",
      "addressLocality": "Douglas",
      "addressRegion": "ON",
      "addressCountry": "CA"
    }
  }
}
</script>'''

contact_schema = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ContactPage",
  "mainEntity": {
    "@type": "LocalBusiness",
    "name": "Andrews Forestry & Construction",
    "telephone": "+1-613-433-6644",
    "email": "andrewsfc@outlook.com",
    "address": {
      "@type": "PostalAddress",
      "addressLocality": "Douglas",
      "addressRegion": "ON",
      "addressCountry": "CA"
    }
  }
}
</script>'''

update_page(
    os.path.join(ROOT, "about", "index.html"),
    ABOUT_CONTENT,
    "About Andrews Forestry & Construction | Douglas, ON Lumber & Excavation",
    "Family-owned pine and cedar lumber, custom sawmilling, excavation, and construction in Douglas, ON and the Ottawa Valley. Call 613-433-6644.",
    "https://andrewsforestryandconstruction.ca/about/",
    about_schema,
)

update_page(
    os.path.join(ROOT, "contact", "index.html"),
    CONTACT_CONTENT,
    "Contact Andrews Forestry & Construction | Douglas, ON",
    "Contact Andrews Forestry & Construction for pine and cedar lumber, sawmilling, and excavation in Douglas and the Ottawa Valley. Call 613-433-6644.",
    "https://andrewsforestryandconstruction.ca/contact/",
    contact_schema,
)

print("About and contact pages updated.")
