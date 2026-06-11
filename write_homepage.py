#!/usr/bin/env python3
"""Generate fully rebranded index.html homepage."""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pine & Cedar Lumber | Excavation Douglas ON | Andrews Forestry & Construction</title>
<meta name="description" content="Andrews Forestry & Construction offers pine and cedar lumber, custom Wood-Mizer sawmilling, excavation, and construction in Douglas, ON and the Ottawa Valley. Call 613-433-6644.">
<meta name="keywords" content="pine lumber Douglas ON, cedar lumber Ottawa Valley, custom sawmilling, excavation Renfrew County, lumber delivery Ontario">
<link rel="canonical" href="https://andrewsforestryandconstruction.ca/" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
"""

# Read existing style block from index
with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as f:
    existing = f.read()
style_start = existing.index("<style>")
style_end = existing.index("</style>") + len("</style>")
STYLE_BLOCK = existing[style_start:style_end]

SCHEMA = """
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Andrews Forestry & Construction",
  "description": "Pine and cedar lumber, custom sawmilling, excavation, and construction serving Douglas, ON and the Ottawa Valley.",
  "url": "https://andrewsforestryandconstruction.ca",
  "telephone": "+1-613-433-6644",
  "email": "andrewsfc@outlook.com",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Douglas",
    "addressRegion": "ON",
    "addressCountry": "CA"
  },
  "sameAs": ["https://www.instagram.com/andrewsforestryandconstruction/"],
  "areaServed": ["Douglas","Renfrew","Pembroke","Eganville","Cobden","Arnprior","Petawawa","Beachburg","Calabogie","Killaloe"],
  "hasOfferCatalog": {
    "@type": "OfferCatalog",
    "name": "Forestry & Construction Services",
    "itemListElement": [
      {"@type": "Offer","itemOffered": {"@type": "Service","name": "Pine Lumber Supply"}},
      {"@type": "Offer","itemOffered": {"@type": "Service","name": "Cedar Lumber Supply"}},
      {"@type": "Offer","itemOffered": {"@type": "Service","name": "Custom Sawmilling"}},
      {"@type": "Offer","itemOffered": {"@type": "Service","name": "Excavation Services"}},
      {"@type": "Offer","itemOffered": {"@type": "Service","name": "Construction Services"}}
    ]
  }
}
</script>
</head>
<body>
"""

NATIVE_CTA = """
<div class="reveal reveal-delay-1" style="padding:2.5rem;border:1px solid var(--border);background:var(--dark-surface);border-radius:12px;text-align:center;">
  <p class="overline" style="margin-bottom:1rem">Get Started</p>
  <h3 class="display display-sm" style="margin-bottom:1.5rem;color:var(--white);">Request a Quote Today</h3>
  <p style="color:var(--text-secondary);margin-bottom:2rem;line-height:1.7;">Call or email with your lumber, milling, or excavation needs. We respond promptly.</p>
  <div style="display:flex;flex-direction:column;gap:1rem;align-items:center;">
    <a href="tel:+16134336644" class="btn-primary" style="width:100%;justify-content:center;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.69 12a19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 3.6 1.27h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.91 9.07a16 16 0 0 0 6.02 6.02l1.36-1.36a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
      Call 613-433-6644
    </a>
    <a href="mailto:andrewsfc@outlook.com" class="btn-outline" style="width:100%;justify-content:center;">Email andrewsfc@outlook.com</a>
    <a href="https://www.instagram.com/andrewsforestryandconstruction/" target="_blank" rel="noopener noreferrer" class="btn-outline" style="width:100%;justify-content:center;">Follow on Instagram</a>
  </div>
</div>
"""

BODY = """
<!-- ========== NAV ========== -->
<nav id="mainNav" role="navigation" aria-label="Main navigation">
  <div class="container">
    <div class="nav-inner">
      <a href="/" class="nav-logo" aria-label="Andrews Forestry & Construction home">
        <span class="nav-logo-main">ANDREWS</span>
        <span class="nav-logo-sub">Forestry & Construction</span>
      </a>
      <div class="nav-links" role="list">
        <a href="/#services" role="listitem">Services</a>
        <a href="/#why" role="listitem">Why Andrews</a>
        <a href="/#process" role="listitem">Our Process</a>
        <a href="/#faq" role="listitem">FAQ</a>
        <a href="/contact/" role="listitem">Contact</a>
      </div>
      <a href="tel:+16134336644" class="nav-phone" aria-label="Call Andrews at 613-433-6644">613-433-6644</a>
    </div>
  </div>
</nav>

<a href="#contact" class="mobile-fab" role="button" aria-label="Request a Quote">
  <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>
  Request a Quote
</a>

<!-- ========== HERO ========== -->
<section id="hero" aria-labelledby="hero-headline">
  <div class="hero-bg" aria-hidden="true" style="background: linear-gradient(rgba(0,0,0,0.55), rgba(0,0,0,0.65)), linear-gradient(135deg, #1a3d22 0%, #2f6b3a 50%, #1a2e1a 100%); opacity: 1;"></div>
  <div class="hero-grid" aria-hidden="true"></div>
  <div class="container">
    <div class="hero-grid-layout" style="display:grid; grid-template-columns: 1fr 1fr; gap: 4rem; align-items: center;">
      <div class="hero-content">
        <div class="hero-eyebrow reveal">
          <span class="overline">Douglas, Ontario · Ottawa Valley</span>
        </div>
        <h1 id="hero-headline" class="display display-lg hero-headline reveal reveal-delay-1" style="font-size:clamp(2.2rem, 5vw, 4rem); line-height:1.15;">
          Pine & Cedar Lumber<br>Plus Excavation<br><em class="gold-text" style="font-style:italic">Built Local</em>
        </h1>
        <p class="hero-sub reveal reveal-delay-2">
          Here at Andrews Forestry & Construction we offer pine and cedar lumber along with excavation services. Located in Douglas, ON — serving the Ottawa Valley with custom sawmilling, lumber delivery, and construction.
        </p>
        <div class="hero-actions reveal reveal-delay-3">
          <a href="#contact" class="btn-primary">
            Request a Quote
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
          </a>
          <a href="tel:+16134336644" class="btn-call">613-433-6644</a>
        </div>
        <div class="hero-stats reveal reveal-delay-4">
          <div class="stat-item">
            <span class="stat-number">Pine</span>
            <span class="stat-label">& Cedar Lumber</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">Custom</span>
            <span class="stat-label">Wood-Mizer Milling</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">Local</span>
            <span class="stat-label">Delivery Available</span>
          </div>
        </div>
      </div>
      <div class="hero-form reveal reveal-delay-4">
        """ + NATIVE_CTA + """
      </div>
    </div>
  </div>
  <div class="hero-scroll" aria-hidden="true">
    <div class="scroll-line"></div>
    <span>Scroll</span>
  </div>
</section>

<!-- ========== TRUST BAR ========== -->
<div class="trust-bar" role="complementary" aria-label="Trust signals">
  <div class="container">
    <div class="trust-bar-inner">
      <div class="trust-item">
        <svg class="trust-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/></svg>
        Family-Owned
      </div>
      <div class="trust-item">
        <svg class="trust-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2L3 7l9 5 9-5-9-5zM3 17l9 5 9-5M3 12l9 5 9-5"/></svg>
        Locally Milled
      </div>
      <div class="trust-item">
        <svg class="trust-icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/></svg>
        Custom Orders
      </div>
      <div class="trust-item">
        <svg class="trust-icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="3" width="15" height="13"/><polygon points="16 8 20 8 23 11 23 16 16 16 16 8"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>
        Delivery Available
      </div>
      <div class="trust-item">
        <svg class="trust-icon" viewBox="0 0 24 24" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg>
        Free Quotes
      </div>
    </div>
  </div>
</div>

<!-- ========== SERVICES ========== -->
<section id="services" aria-labelledby="services-heading">
  <div class="container">
    <div class="services-header">
      <div>
        <p class="overline reveal">What We Do</p>
        <h2 id="services-heading" class="display display-md reveal reveal-delay-1">Forestry & Construction<br>Services We Provide.</h2>
        <div class="gold-line reveal reveal-delay-2"></div>
        <p style="color:var(--text-muted);line-height:1.8;font-size:0.95rem;" class="reveal reveal-delay-2">
          From locally milled pine and cedar lumber to excavation and custom builds — Andrews handles it all from our Douglas, ON operation. Quality materials, fair pricing, and delivery across the Ottawa Valley.
        </p>
        <a href="#contact" class="btn-primary reveal reveal-delay-3" style="margin-top:2rem;display:inline-flex">Get a Quote →</a>
      </div>
      <div class="reveal reveal-delay-2">
        <div style="width:100%;height:320px;border-radius:12px;background:linear-gradient(135deg,#1a3d22,#2f6b3a,#3f8a4a);box-shadow:0 20px 40px rgba(0,0,0,0.15);display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,0.7);font-size:0.75rem;letter-spacing:0.15em;text-transform:uppercase;">Add lumber yard photo</div>
      </div>
    </div>

    <div class="services-grid reveal">
      <a href="/services/pine-lumber/" class="service-card" tabindex="0" style="text-decoration:none;">
        <span class="service-num" aria-hidden="true">01</span>
        <h3 class="service-title">Pine Lumber</h3>
        <p class="service-desc">Dimensional and rough-cut pine for framing, fencing, decking, barns, and custom projects. Milled on-site and delivered across the Ottawa Valley.</p>
        <div class="service-tags">
          <span class="tag">2x4 & 2x6</span>
          <span class="tag">Rough-Cut</span>
          <span class="tag">Custom Lengths</span>
        </div>
      </a>
      <a href="/services/cedar-lumber/" class="service-card" tabindex="0" style="text-decoration:none;">
        <span class="service-num" aria-hidden="true">02</span>
        <h3 class="service-title">Cedar Lumber</h3>
        <p class="service-desc">Premium cedar for decks, fences, pergolas, and outdoor structures. Natural rot resistance built for Ottawa Valley weather.</p>
        <div class="service-tags">
          <span class="tag">Deck Boards</span>
          <span class="tag">Fence Posts</span>
          <span class="tag">Timbers</span>
        </div>
      </a>
      <a href="/services/custom-sawmilling/" class="service-card" tabindex="0" style="text-decoration:none;">
        <span class="service-num" aria-hidden="true">03</span>
        <h3 class="service-title">Custom Sawmilling</h3>
        <p class="service-desc">Wood-Mizer portable sawmill on-site in Douglas. Your logs, your dimensions — pine, cedar, and select hardwoods milled to spec.</p>
        <div class="service-tags">
          <span class="tag">Wood-Mizer</span>
          <span class="tag">Live-Edge Slabs</span>
          <span class="tag">Custom Cuts</span>
        </div>
      </a>
      <a href="/services/excavation/" class="service-card" tabindex="0" style="text-decoration:none;">
        <span class="service-num" aria-hidden="true">04</span>
        <h3 class="service-title">Excavation</h3>
        <p class="service-desc">Land clearing, grading, trenching, and site preparation for residential and agricultural projects throughout Renfrew County.</p>
        <div class="service-tags">
          <span class="tag">Land Clearing</span>
          <span class="tag">Grading</span>
          <span class="tag">Trenching</span>
        </div>
      </a>
    </div>
    <div style="text-align:center;margin-top:2rem;" class="reveal">
      <a href="/services/construction/" class="btn-outline">Construction Services →</a>
    </div>
  </div>
</section>

<!-- ========== OUR WORK ========== -->
<section id="transformations" aria-labelledby="ba-heading">
  <div class="container">
    <p class="overline reveal">Our Work</p>
    <h2 id="ba-heading" class="display display-md reveal reveal-delay-1">Projects & Products</h2>
    <p style="color:var(--text-muted);margin-top:1rem;max-width:500px;font-size:0.95rem" class="reveal reveal-delay-2">
      Lumber deliveries, sawmilling, excavation, and construction across the Ottawa Valley. Add client photos from Instagram before launch.
    </p>
    <div class="ba-grid">
      <div class="ba-card reveal">
        <div class="ba-visual" style="grid-template-columns:1fr;">
          <div style="height:260px;background:linear-gradient(135deg,#1a3d22,#2f6b3a);display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,0.6);font-size:0.7rem;letter-spacing:0.15em;text-transform:uppercase;">Lumber Delivery Photo</div>
        </div>
        <div class="ba-info">
          <div class="project-type">Lumber · Ottawa Valley</div>
          <h4>Pine & Cedar Lumber Delivery</h4>
          <p>Fresh-milled lumber delivered to your site</p>
        </div>
      </div>
      <div class="ba-card reveal reveal-delay-1">
        <div class="ba-visual" style="grid-template-columns:1fr;">
          <div style="height:260px;background:linear-gradient(135deg,#2f6b3a,#3f8a4a);display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,0.6);font-size:0.7rem;letter-spacing:0.15em;text-transform:uppercase;">Wood-Mizer Milling Photo</div>
        </div>
        <div class="ba-info">
          <div class="project-type">Sawmilling · Douglas, ON</div>
          <h4>Custom Wood-Mizer Sawmilling</h4>
          <p>Logs milled to your exact specifications</p>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ========== WHY CHOOSE ========== -->
<section id="why" aria-labelledby="why-heading">
  <div class="container">
    <p class="overline reveal">Why Andrews</p>
    <h2 id="why-heading" class="display display-md reveal reveal-delay-1">Why Ottawa Valley<br>Customers Choose Andrews.</h2>
    <div class="why-grid">
      <div class="why-card reveal">
        <div class="why-number" aria-hidden="true">01</div>
        <div class="why-content">
          <h3>Locally Milled, Locally Delivered</h3>
          <p>Our pine and cedar is milled right here in Douglas — not shipped from hundreds of kilometres away. Fresher lumber, shorter lead times, and support for a local family business.</p>
        </div>
      </div>
      <div class="why-card reveal reveal-delay-1">
        <div class="why-number" aria-hidden="true">02</div>
        <div class="why-content">
          <h3>One Stop: Lumber to Excavation</h3>
          <p>Need lumber for a build and the site cleared first? Andrews handles forestry, milling, excavation, and construction — one contractor, one point of contact.</p>
        </div>
      </div>
      <div class="why-card reveal reveal-delay-2">
        <div class="why-number" aria-hidden="true">03</div>
        <div class="why-content">
          <h3>Custom Orders Welcome</h3>
          <p>No big-box minimums. Order the dimensions, quantities, and species you need. Our Wood-Mizer cuts custom widths, lengths, and live-edge slabs.</p>
        </div>
      </div>
      <div class="why-card reveal reveal-delay-3">
        <div class="why-number" aria-hidden="true">04</div>
        <div class="why-content">
          <h3>Fair, Transparent Pricing</h3>
          <p>Because we mill our own lumber, you skip the retail markup. Straightforward quotes with no hidden fees — just honest Ottawa Valley pricing.</p>
        </div>
      </div>
      <div class="why-card reveal">
        <div class="why-number" aria-hidden="true">05</div>
        <div class="why-content">
          <h3>Family-Owned & Accountable</h3>
          <p>You're dealing directly with the people doing the work. Our reputation in Douglas and the Ottawa Valley is built on showing up, delivering quality, and standing behind every order.</p>
        </div>
      </div>
      <div class="why-card reveal reveal-delay-1">
        <div class="why-number" aria-hidden="true">06</div>
        <div class="why-content">
          <h3>Delivery Across the Valley</h3>
          <p>We deliver lumber and logs throughout Renfrew County — Renfrew, Pembroke, Arnprior, Eganville, Cobden, and surrounding communities.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ========== TESTIMONIALS ========== -->
<section id="testimonials" aria-labelledby="testimonials-heading">
  <div class="container">
    <p class="overline reveal">Client Feedback</p>
    <h2 id="testimonials-heading" class="display display-md reveal reveal-delay-1">What Customers Say</h2>
    <p style="color:var(--text-muted);margin-top:0.5rem;font-size:0.85rem;font-style:italic" class="reveal reveal-delay-2">
      Replace with verified reviews before launch
    </p>
    <div class="testimonials-grid">
      <div class="testimonial-card reveal">
        <div class="stars" aria-label="5 out of 5 stars"><span class="star">★</span><span class="star">★</span><span class="star">★</span><span class="star">★</span><span class="star">★</span></div>
        <p class="testimonial-text">"Great quality pine lumber and they delivered right to our build site in Renfrew. Fair price and very easy to work with."</p>
        <div class="testimonial-author">
          <div class="author-avatar">HB</div>
          <div><div class="author-name">Home Builder</div><div class="author-role">Renfrew, ON</div></div>
        </div>
      </div>
      <div class="testimonial-card reveal reveal-delay-1">
        <div class="stars" aria-label="5 out of 5 stars"><span class="star">★</span><span class="star">★</span><span class="star">★</span><span class="star">★</span><span class="star">★</span></div>
        <p class="testimonial-text">"Had them mill cedar for our deck and fence. The Wood-Mizer cuts were clean and the wood was fresh. Highly recommend."</p>
        <div class="testimonial-author">
          <div class="author-avatar">CP</div>
          <div><div class="author-name">Cottage Owner</div><div class="author-role">Calabogie, ON</div></div>
        </div>
      </div>
      <div class="testimonial-card reveal reveal-delay-2">
        <div class="stars" aria-label="5 out of 5 stars"><span class="star">★</span><span class="star">★</span><span class="star">★</span><span class="star">★</span><span class="star">★</span></div>
        <p class="testimonial-text">"Used Andrews for land clearing and lumber for our garage build. One call handled everything from excavation to delivery."</p>
        <div class="testimonial-author">
          <div class="author-avatar">FP</div>
          <div><div class="author-name">Farm Property</div><div class="author-role">Douglas, ON</div></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ========== PROCESS ========== -->
<section id="process" aria-labelledby="process-heading">
  <div class="container">
    <p class="overline reveal">How It Works</p>
    <h2 id="process-heading" class="display display-md reveal reveal-delay-1">Our Simple<br>4-Step Process.</h2>
    <div class="process-steps">
      <div class="process-step reveal">
        <div class="step-number">1</div>
        <h3 class="step-title">Tell Us What You Need</h3>
        <p class="step-desc">Call, email, or message us with your lumber, milling, or excavation requirements. We'll discuss dimensions, quantities, and timeline.</p>
      </div>
      <div class="process-step reveal reveal-delay-1">
        <div class="step-number">2</div>
        <h3 class="step-title">Get Your Quote</h3>
        <p class="step-desc">We provide a clear, itemized quote — no surprises. For excavation, we'll visit your property in the Ottawa Valley.</p>
      </div>
      <div class="process-step reveal reveal-delay-2">
        <div class="step-number">3</div>
        <h3 class="step-title">We Mill & Build</h3>
        <p class="step-desc">Your lumber is milled on our Wood-Mizer, excavation is completed, or construction begins — all managed by our team.</p>
      </div>
      <div class="process-step reveal reveal-delay-3">
        <div class="step-number">4</div>
        <h3 class="step-title">Delivery or Pickup</h3>
        <p class="step-desc">We deliver to your site across the Ottawa Valley, or you can pick up at our Douglas location.</p>
      </div>
    </div>
  </div>
</section>

<!-- ========== EMERGENCY CTA ========== -->
<section id="emergency" aria-labelledby="emergency-heading">
  <div class="container">
    <div class="emergency-inner">
      <div>
        <div class="emergency-badge"><span class="pulse"></span> Ready to Order</div>
        <h2 id="emergency-heading" class="display display-md">Need Lumber<br>or Site Work?</h2>
        <p>Whether it's a truckload of pine, custom cedar milling, or excavation for your next project — call Andrews today. We serve Douglas and the entire Ottawa Valley.</p>
      </div>
      <div style="display:flex;flex-direction:column;gap:1rem;align-items:flex-start;flex-shrink:0">
        <a href="tel:+16134336644" class="btn-primary" style="white-space:nowrap">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.69 12a19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 3.6 1.27h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.91 9.07a16 16 0 0 0 6.02 6.02l1.36-1.36a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
          Call 613-433-6644
        </a>
        <a href="#contact" class="btn-outline" style="white-space:nowrap">Request a Quote</a>
      </div>
    </div>
  </div>
</section>

<!-- ========== CERTIFICATIONS ========== -->
<div class="certs-strip" role="complementary" aria-label="Credentials">
  <div class="container">
    <div class="certs-inner">
      <div class="cert-item"><div class="cert-badge"><svg viewBox="0 0 24 24"><path d="M12 2L3 7l9 5 9-5-9-5zM3 17l9 5 9-5M3 12l9 5 9-5"/></svg></div><span class="cert-name">Locally Milled</span></div>
      <div class="cert-item"><div class="cert-badge"><svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg></div><span class="cert-name">Fully Insured</span></div>
      <div class="cert-item"><div class="cert-badge"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg></div><span class="cert-name">Fast Turnaround</span></div>
      <div class="cert-item"><div class="cert-badge"><svg viewBox="0 0 24 24"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg></div><span class="cert-name">Douglas, ON</span></div>
      <div class="cert-item"><div class="cert-badge"><svg viewBox="0 0 24 24"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/></svg></div><span class="cert-name">Family-Owned</span></div>
    </div>
  </div>
</div>

<!-- ========== CONTACT ========== -->
<section id="contact" aria-labelledby="contact-heading">
  <div class="container">
    <div class="contact-header" style="text-align: center; margin-bottom: 4rem;">
      <p class="overline reveal">Get In Touch</p>
      <h2 id="contact-heading" class="display display-md reveal reveal-delay-1">Request Your Free<br>Quote.</h2>
      <p style="color:var(--text-muted);margin-top:1rem;font-size:0.95rem;max-width:500px;margin-left:auto;margin-right:auto;" class="reveal reveal-delay-2">
        Call or email us with your project details. We respond to all inquiries promptly.
      </p>
    </div>
    <div class="contact-grid">
      <div class="contact-info-wrapper reveal" style="display:grid; grid-template-columns: 1fr 1fr; gap: 2rem;">
        <div class="contact-info" style="gap:1.5rem">
          <div class="contact-detail"><span class="label">Phone</span><a href="tel:+16134336644">613-433-6644</a></div>
          <div class="contact-detail"><span class="label">Email</span><a href="mailto:andrewsfc@outlook.com">andrewsfc@outlook.com</a></div>
          <div class="contact-detail"><span class="label">Location</span><span>Douglas, ON</span></div>
          <div class="contact-detail"><span class="label">Instagram</span><a href="https://www.instagram.com/andrewsforestryandconstruction/" target="_blank" rel="noopener noreferrer">@andrewsforestryandconstruction</a></div>
          <div class="contact-detail"><span class="label">Map</span><a href="https://maps.app.goo.gl/rei7Y73avC3PkpV16" target="_blank" rel="noopener noreferrer">View on Google Maps</a></div>
        </div>
        <div style="padding:2rem;border:1px solid var(--border);background:rgba(47,107,58,0.04);border-radius:12px;">
          <p class="overline" style="margin-bottom:1rem">Why customers call us</p>
          <ul style="list-style:none;display:flex;flex-direction:column;gap:0.75rem">
            <li style="font-size:0.85rem;color:var(--text-secondary);display:flex;align-items:center;gap:0.75rem"><span style="color:var(--gold);">✓</span> Free quotes on lumber & excavation</li>
            <li style="font-size:0.85rem;color:var(--text-secondary);display:flex;align-items:center;gap:0.75rem"><span style="color:var(--gold);">✓</span> Custom sawmilling to your specs</li>
            <li style="font-size:0.85rem;color:var(--text-secondary);display:flex;align-items:center;gap:0.75rem"><span style="color:var(--gold);">✓</span> Delivery across the Ottawa Valley</li>
            <li style="font-size:0.85rem;color:var(--text-secondary);display:flex;align-items:center;gap:0.75rem"><span style="color:var(--gold);">✓</span> Family-owned in Douglas, ON</li>
            <li style="font-size:0.85rem;color:var(--text-secondary);display:flex;align-items:center;gap:0.75rem"><span style="color:var(--gold);">✓</span> Pine, cedar & excavation services</li>
          </ul>
        </div>
      </div>
      """ + NATIVE_CTA.replace('reveal reveal-delay-1', 'reveal reveal-delay-1 contact-cta') + """
    </div>
  </div>
</section>

<!-- ========== AREAS SERVED ========== -->
<section id="areas" aria-labelledby="areas-heading">
  <div class="container">
    <div class="areas-content">
      <div>
        <p class="overline reveal">Service Coverage</p>
        <h2 id="areas-heading" class="display display-md reveal reveal-delay-1">Ottawa Valley<br>Areas We Serve.</h2>
        <div class="gold-line reveal reveal-delay-2"></div>
        <p style="color:var(--text-muted);font-size:0.95rem;line-height:1.8;margin-bottom:2rem" class="reveal reveal-delay-3">
          Based in Douglas, ON, we deliver lumber and provide excavation and construction services throughout Renfrew County and the Ottawa Valley.
        </p>
        <a href="/contact/" class="btn-primary reveal reveal-delay-4">Check Your Area →</a>
      </div>
      <div>
        <div class="areas-list reveal reveal-delay-1">
          <a href="/areas/douglas/" class="area-item" style="text-decoration:none;display:block;">Douglas</a>
          <a href="/areas/renfrew/" class="area-item" style="text-decoration:none;display:block;">Renfrew</a>
          <a href="/areas/pembroke/" class="area-item" style="text-decoration:none;display:block;">Pembroke</a>
          <a href="/areas/eganville/" class="area-item" style="text-decoration:none;display:block;">Eganville</a>
          <a href="/areas/cobden/" class="area-item" style="text-decoration:none;display:block;">Cobden</a>
          <a href="/areas/arnprior/" class="area-item" style="text-decoration:none;display:block;">Arnprior</a>
          <a href="/areas/petawawa/" class="area-item" style="text-decoration:none;display:block;">Petawawa</a>
          <a href="/areas/beachburg/" class="area-item" style="text-decoration:none;display:block;">Beachburg</a>
          <a href="/areas/calabogie/" class="area-item" style="text-decoration:none;display:block;">Calabogie</a>
          <a href="/areas/killaloe/" class="area-item" style="text-decoration:none;display:block;">Killaloe</a>
        </div>
        <div class="map-embed" role="region" aria-label="Andrews Forestry location map">
          <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d2878!2d-77.05!3d45.55!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x0!2zRG91Z2xhcywgT04!5e0!3m2!1sen!2sca!4v1" width="100%" height="100%" style="border:0" allowfullscreen="" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Andrews Forestry & Construction — Douglas, ON"></iframe>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ========== FAQ ========== -->
<section id="faq" aria-labelledby="faq-heading">
  <div class="container">
    <div class="faq-header">
      <p class="overline reveal">Common Questions</p>
      <h2 id="faq-heading" class="display display-md reveal reveal-delay-1">Frequently Asked Questions<br>About Our Services.</h2>
    </div>
    <div class="faq-grid reveal reveal-delay-2" style="max-width: 800px; margin: 0 auto;">
      <details class="faq-item">
        <summary class="faq-question">What areas does Andrews Forestry serve?<span class="faq-icon">+</span></summary>
        <div class="faq-answer"><p>We serve Douglas and the entire Ottawa Valley including Renfrew, Pembroke, Eganville, Cobden, Arnprior, Petawawa, Beachburg, Calabogie, and Killaloe.</p></div>
      </details>
      <details class="faq-item">
        <summary class="faq-question">What types of lumber do you offer?<span class="faq-icon">+</span></summary>
        <div class="faq-answer"><p>We supply pine and cedar lumber in standard dimensional sizes and custom cuts. Pine is ideal for framing and general construction; cedar is best for decks, fences, and outdoor projects.</p></div>
      </details>
      <details class="faq-item">
        <summary class="faq-question">Do you offer custom sawmilling?<span class="faq-icon">+</span></summary>
        <div class="faq-answer"><p>Yes. We operate a Wood-Mizer portable sawmill at our Douglas location. Bring your logs or order from our stock — we mill to your exact dimensions including live-edge slabs.</p></div>
      </details>
      <details class="faq-item">
        <summary class="faq-question">Do you deliver lumber?<span class="faq-icon">+</span></summary>
        <div class="faq-answer"><p>Yes, we deliver pine and cedar lumber throughout Renfrew County and the Ottawa Valley. Delivery fees depend on distance and load size. Pickup at our Douglas yard is also available.</p></div>
      </details>
      <details class="faq-item">
        <summary class="faq-question">What excavation services do you provide?<span class="faq-icon">+</span></summary>
        <div class="faq-answer"><p>We offer land clearing, grading, trenching, driveway preparation, and general site work for residential and agricultural properties in the Ottawa Valley.</p></div>
      </details>
      <details class="faq-item">
        <summary class="faq-question">How do I get a quote?<span class="faq-icon">+</span></summary>
        <div class="faq-answer"><p>Call 613-433-6644, email andrewsfc@outlook.com, or message us on Instagram @andrewsforestryandconstruction. Tell us what you need and we'll provide a free quote.</p></div>
      </details>
    </div>
  </div>
</section>

<!-- ========== FINAL CTA ========== -->
<section id="final-cta" aria-labelledby="final-cta-heading">
  <div class="container">
    <p class="overline reveal">Ready to Build?</p>
    <h2 id="final-cta-heading" class="display display-lg reveal reveal-delay-1">
      Quality Lumber<br>Starts <span class="gold-text">Local.</span>
    </h2>
    <p class="reveal reveal-delay-2">Whether you need a truckload of pine, custom cedar milling, or excavation for your next project — Andrews Forestry & Construction is ready to help.</p>
    <div class="cta-btns reveal reveal-delay-3">
      <a href="tel:+16134336644" class="btn-primary">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.69 12a19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 3.6 1.27h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L7.91 9.07a16 16 0 0 0 6.02 6.02l1.36-1.36a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
        Call 613-433-6644
      </a>
      <a href="#contact" class="btn-outline">Request a Quote →</a>
    </div>
  </div>
</section>

<!-- ========== FOOTER ========== -->
<footer role="contentinfo">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-logo">
          <span style="font-family:'Cormorant Garamond',serif;font-size:1.6rem;font-weight:300;letter-spacing:0.08em">ANDREWS</span>
          <span style="font-size:0.6rem;letter-spacing:0.25em;text-transform:uppercase;color:var(--gold);display:block;margin-top:2px">Forestry & Construction</span>
        </div>
        <p class="footer-desc">Pine and cedar lumber, custom sawmilling, excavation, and construction serving Douglas and the Ottawa Valley. Family-owned and locally milled.</p>
        <a href="tel:+16134336644" style="color:var(--gold);text-decoration:none;font-size:1.1rem;font-weight:500">613-433-6644</a>
      </div>
      <div class="footer-col">
        <h5>Services</h5>
        <ul>
          <li><a href="/services/pine-lumber/">Pine Lumber</a></li>
          <li><a href="/services/cedar-lumber/">Cedar Lumber</a></li>
          <li><a href="/services/custom-sawmilling/">Custom Sawmilling</a></li>
          <li><a href="/services/excavation/">Excavation</a></li>
          <li><a href="/services/construction/">Construction</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h5>Company</h5>
        <ul>
          <li><a href="/about/">About Us</a></li>
          <li><a href="/#why">Why Andrews</a></li>
          <li><a href="/blog/">Blog</a></li>
          <li><a href="/#faq">FAQ</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h5>Contact</h5>
        <ul>
          <li><a href="tel:+16134336644">613-433-6644</a></li>
          <li><a href="mailto:andrewsfc@outlook.com">andrewsfc@outlook.com</a></li>
          <li><span style="color:var(--text-muted)">Douglas, ON</span></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Andrews Forestry & Construction. All rights reserved.</p>
      <p>Ottawa Valley Forestry & Construction · Douglas, Ontario, Canada</p>
    </div>
  </div>
</footer>

<script>
(function(){
  var nav = document.getElementById('mainNav');
  window.addEventListener('scroll', function(){
    nav.classList.toggle('scrolled', window.scrollY > 60);
  }, {passive: true});
  var reveals = document.querySelectorAll('.reveal');
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){
      if(e.isIntersecting){e.target.classList.add('visible');io.unobserve(e.target)}
    });
  },{threshold:0.12,rootMargin:'0px 0px -40px 0px'});
  reveals.forEach(function(r){io.observe(r)});
  document.querySelectorAll('a[href^="#"]').forEach(function(a){
    a.addEventListener('click', function(e){
      var target = document.querySelector(a.getAttribute('href'));
      if(target){e.preventDefault();target.scrollIntoView({behavior:'smooth',block:'start'})}
    });
  });
})();
</script>
</body>
</html>
"""

# Fix emergency section background - remove cracked_concrete reference in CSS
STYLE_BLOCK = STYLE_BLOCK.replace("url('/RESTORTATION/images/cracked_concrete.png')", "linear-gradient(135deg, #1a3d22, #2f6b3a)")

html = HEAD + STYLE_BLOCK + SCHEMA + BODY
with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("Homepage written.")
