#!/usr/bin/env python3
"""Generate merchandise page from about template."""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(ROOT, "about", "index.html"), encoding="utf-8") as f:
    html = f.read()

MERCH_STYLES = """
.product-grid{display:grid;grid-template-columns:1fr 1fr;gap:4rem;align-items:start}
@media(max-width:900px){.product-grid{grid-template-columns:1fr;gap:2.5rem}}
.product-image-wrap{border-radius:12px;overflow:hidden;border:1px solid var(--border);box-shadow:0 20px 40px rgba(0,0,0,0.08);background:var(--dark-surface)}
.product-image-wrap img{width:100%;height:auto;display:block}
.product-badge{display:inline-block;font-family:var(--font-condensed);font-size:0.7rem;letter-spacing:0.15em;text-transform:uppercase;color:var(--gold);border:1px solid rgba(47,107,58,0.3);padding:0.35rem 0.75rem;border-radius:4px;margin-bottom:1rem}
.product-price{font-family:var(--font-display);font-size:1.5rem;font-weight:700;color:var(--white);margin:1rem 0}
.product-features{list-style:none;padding:0;margin:1.5rem 0;display:flex;flex-direction:column;gap:0.75rem}
.product-features li{font-size:0.9rem;color:var(--text-secondary);display:flex;gap:0.6rem;align-items:flex-start}
.product-features li span{color:var(--gold);font-weight:700}
.product-actions{display:flex;flex-wrap:wrap;gap:1rem;margin-top:2rem}
"""

html = html.replace("</style>", MERCH_STYLES + "\n</style>", 1)

html = re.sub(r"<title>.*?</title>", "<title>Merchandise | Andrews Forestry & Construction</title>", html)
html = re.sub(
    r'<meta name="description"[^>]+>',
    '<meta name="description" content="Shop Andrews Forestry & Construction merchandise. Official branded trucker hat with embroidered logo. Order by phone or email. Douglas, ON.">',
    html,
)
html = re.sub(
    r'<meta name="keywords"[^>]+>',
    '<meta name="keywords" content="Andrews Forestry hat, merchandise Douglas ON, branded trucker hat Ottawa Valley">',
    html,
)
html = re.sub(
    r'<link rel="canonical"[^>]+>',
    '<link rel="canonical" href="https://andrewsforestryandconstruction.ca/merchandise/" />',
    html,
)
html = re.sub(
    r'<script type="application/ld\+json">.*?</script>',
    """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Andrews Forestry & Construction Trucker Hat",
  "description": "Official Andrews Forestry & Construction trucker hat with embroidered tree logo. Charcoal grey front panels, black mesh back.",
  "image": "https://andrewsforestryandconstruction.ca/assets/merch-hat.jpg",
  "brand": {
    "@type": "Brand",
    "name": "Andrews Forestry & Construction"
  },
  "offers": {
    "@type": "Offer",
    "availability": "https://schema.org/InStock",
    "priceCurrency": "CAD",
    "seller": {
      "@type": "Organization",
      "name": "Andrews Forestry & Construction"
    }
  }
}
</script>""",
    html,
    flags=re.DOTALL,
)

hero = """<!-- ========== PAGE HERO ========== -->
<section id="page-hero" style="padding-top: 10rem; padding-bottom: 5rem; background: var(--near-black); border-bottom: 1px solid var(--border); position: relative; overflow: hidden; color: #ffffff !important;">
  <div class="hero-bg" aria-hidden="true" style="background: linear-gradient(135deg, #1a3d22 0%, #2f6b3a 50%, #1a2e1a 100%); opacity: 1; position: absolute; inset: 0;"></div>
  <div class="container" style="position: relative; z-index: 2;">
    <div style="margin-bottom: 1.5rem;">
      <span class="overline"><a href="/" style="color: var(--gold); text-decoration: none;">Home</a> → <span style="color: var(--white);">Merchandise</span></span>
    </div>
    <h1 class="display display-md" style="margin-bottom: 1.5rem; color: #ffffff !important;">Andrews Merchandise</h1>
    <p style="color: rgba(255, 255, 255, 0.85); max-width: 600px; font-size: 1.1rem; line-height: 1.7;">Rep the brand. Official Andrews Forestry & Construction gear — order by phone, email, or Instagram.</p>
  </div>
</section>

<!-- ========== PAGE CONTENT ========== -->
<section id="page-content" style="background: #ffffff; padding: 6rem 0; color: #0f172a;">
  <div class="container">
    <div class="product-grid">
      <div class="product-image-wrap reveal">
        <img src="/assets/merch-hat.jpg" alt="Andrews Forestry & Construction branded trucker hat with embroidered logo">
      </div>
      <div class="reveal reveal-delay-1">
        <span class="product-badge">Official Merch</span>
        <h2 class="display display-sm" style="margin-bottom: 0.75rem;">Andrews Trucker Hat</h2>
        <p style="color:var(--text-secondary);line-height:1.8;margin-bottom:1rem;">
          Show your Andrews pride with our official trucker hat. Embroidered tree logo and company name on a charcoal grey cap with black mesh back — built for the job site and everyday wear.
        </p>
        <p class="product-price">Contact for pricing</p>
        <ul class="product-features">
          <li><span>✓</span> Embroidered Andrews Forestry & Construction logo</li>
          <li><span>✓</span> Charcoal grey front panels with black mesh back</li>
          <li><span>✓</span> Adjustable snapback fit</li>
          <li><span>✓</span> One size fits most</li>
          <li><span>✓</span> Pickup in Douglas, ON or arrange delivery</li>
        </ul>
        <div class="product-actions">
          <a href="tel:+16134336644" class="btn-primary">Call to Order</a>
          <a href="mailto:andrewsfc@outlook.com?subject=Hat%20Order%20Inquiry" class="btn-outline">Email to Order</a>
          <a href="https://www.instagram.com/andrewsforestryandconstruction/" target="_blank" rel="noopener noreferrer" class="btn-outline">Message on Instagram</a>
        </div>
      </div>
    </div>
    <p style="text-align:center;color:var(--text-muted);font-size:0.85rem;margin-top:4rem;">
      More merchandise coming soon. Follow <a href="https://www.instagram.com/andrewsforestryandconstruction/" style="color:var(--gold);text-decoration:none;">@andrewsforestryandconstruction</a> for updates.
    </p>
  </div>
</section>
"""

html = re.sub(
    r"<!-- ========== PAGE HERO ========== -->.*?<!-- ========== CONTACT & QUOTE FORM ========== -->",
    hero + "\n<!-- ========== CONTACT & QUOTE FORM ========== -->",
    html,
    flags=re.DOTALL,
)

# Add Merchandise to nav if not present
if 'href="/merchandise/"' not in html:
    html = html.replace(
        '<a href="/contact/" role="listitem">Contact</a>',
        '<a href="/merchandise/" role="listitem">Merchandise</a>\n        <a href="/contact/" role="listitem">Contact</a>',
    )

# Footer company links
html = html.replace(
    '<li><a href="/about/">About Us</a></li>',
    '<li><a href="/about/">About Us</a></li>\n          <li><a href="/merchandise/">Merchandise</a></li>',
    1,
)

os.makedirs(os.path.join(ROOT, "merchandise"), exist_ok=True)
with open(os.path.join(ROOT, "merchandise", "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("Created merchandise/index.html")
