#!/usr/bin/env python3
"""Andrews Forestry & Construction rebrand automation."""
import os
import re
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "andrewsforestryandconstruction.ca"
PHONE = "613-433-6644"
PHONE_TEL = "+16134336644"
EMAIL = "andrewsfc@outlook.com"
LOCATION = "Douglas, ON"
MAPS_URL = "https://maps.app.goo.gl/rei7Y73avC3PkpV16"

# Site-facing HTML (exclude RESTORTATION internal tools)
SITE_DIRS = ["about", "contact", "blog", "services", "areas"]
SITE_FILES = ["index.html"]

THEME_REPLACEMENTS = [
    ("--gold: #b91c1c", "--gold: #2f6b3a"),
    ("--gold-light: #dc2626", "--gold-light: #3f8a4a"),
    ("--gold-pale: #fef2f2", "--gold-pale: #eef5ef"),
    ("#ea580c", "#4a9c54"),
    ("rgba(185,28,28,", "rgba(47,107,58,"),
    ("rgba(225,29,72,", "rgba(47,107,58,"),
]

BRANDING_REPLACEMENTS = [
    ("Decora Building Restoration Ltd", "Andrews Forestry & Construction"),
    ("Decora Building Restoration", "Andrews Forestry & Construction"),
    ("Building Restoration Ltd", "Forestry & Construction"),
    ("Building Restoration", "Forestry & Construction"),
    ("DECORA", "ANDREWS"),
    ("+1-416-285-7788", "+1-613-433-6644"),
    ("+14162857788", PHONE_TEL),
    ("416-285-7788", PHONE),
    ("info@decorarestoration.com", EMAIL),
    ("decorarestoration.com", DOMAIN),
    ("319 Comstock Rd<br>Scarborough, ON M1L 2H3", LOCATION),
    ("319 Comstock Rd, Scarborough", LOCATION),
    ("319 Comstock Rd", LOCATION),
    ("Scarborough, ON M1L 2H3", LOCATION),
    ('addressLocality": "Scarborough"', 'addressLocality": "Douglas"'),
    ('postalCode": "M1L 2H3"', 'postalCode": "K0J 1S0"'),
    ("Why Decora", "Why Andrews"),
    ("Call Decora at", "Call Andrews at"),
    ("Decora Building Restoration home", "Andrews Forestry & Construction home"),
    ("Decora office location", "Andrews Forestry & Construction location"),
    ("Decora office location map", "Andrews Forestry & Construction location map"),
    ("Request Assessment", "Request a Quote"),
    ("Request Free Site Assessment", "Request a Quote"),
    ("Request Your Free<br>Site Assessment.", "Request Your Free<br>Quote."),
    ("content:'DECORA'", "content:'ANDREWS'"),
    ("Decora serves", "Andrews serves"),
    ("At Decora", "At Andrews"),
    ("Decora provides", "Andrews provides"),
    ("Decora regularly", "Andrews regularly"),
    ("Decora is", "Andrews is"),
    ("Decora handles", "Andrews handles"),
    ("Decora has", "Andrews has"),
    ("working with Decora", "working with Andrews"),
    ("Choose Decora", "Choose Andrews"),
    ("© 2025 Decora", "© 2026 Andrews"),
    ("Toronto's Restoration Authority Since 1990", "Ottawa Valley Forestry & Construction"),
    ("Toronto's Restoration Authority", "Ottawa Valley Lumber & Excavation"),
    ("GTA Since 1990", "Douglas, ON"),
    ("Serving the Greater Toronto Area since 1990", "Serving Douglas and the Ottawa Valley"),
    ("family-owned commercial restoration", "family-owned lumber and excavation"),
    ("building restoration", "forestry and construction"),
    ("Building restoration", "Forestry and construction"),
]

SERVICE_RENAMES = {
    "building-envelope": "pine-lumber",
    "balcony-restoration": "cedar-lumber",
    "masonry-repair": "custom-sawmilling",
    "parking-garage-restoration": "excavation",
    "maintenance-programs": "construction",
}

AREA_RENAMES = {
    "toronto": "douglas",
    "scarborough": "renfrew",
    "north-york": "pembroke",
    "etobicoke": "eganville",
    "mississauga": "cobden",
    "brampton": "arnprior",
    "markham": "petawawa",
    "richmond-hill": "beachburg",
    "vaughan": "calabogie",
    "oakville": "killaloe",
    "brampton": "barrys-bay",  # will be overwritten - need 11 areas
}

# Fix: we have 11 area dirs, need unique mapping
AREA_RENAMES = {
    "toronto": "douglas",
    "scarborough": "renfrew",
    "north-york": "pembroke",
    "etobicoke": "eganville",
    "mississauga": "cobden",
    "brampton": "arnprior",
    "markham": "petawawa",
    "richmond-hill": "beachburg",
    "vaughan": "calabogie",
    "oakville": "killaloe",
    # 11th - use one more from plan: barrys-bay - rename brampton was arnprior, we need 11th
    # Actually we have: brampton, etobicoke, markham, mississauga, north-york, oakville, richmond-hill, scarborough, toronto, vaughan = 10
    # Wait list had 11: brampton, etobicoke, markham, mississauga, north-york, oakville, richmond-hill, scarborough, toronto, vaughan = 10 dirs
    # Plan says 11 including douglas. We have 10 GTA areas. Map 10 to 10 Ottawa Valley towns.
}

BLOG_RENAMES = {
    "what-is-building-envelope-restoration": "pine-vs-cedar-lumber",
    "5-signs-condo-balcony-needs-attention": "why-custom-sawmilling",
}

SERVICES_DATA = {
    "pine-lumber": {
        "title": "Pine Lumber Douglas ON | Andrews Forestry & Construction",
        "description": "Quality pine lumber milled and delivered in Douglas and the Ottawa Valley. Custom dimensions, competitive pricing. Call 613-433-6644.",
        "keywords": "pine lumber Douglas ON, pine lumber Ottawa Valley, lumber delivery Renfrew County",
        "h1": "Pine Lumber in Douglas & the Ottawa Valley",
        "subtitle": "Locally sourced and milled pine lumber for construction, fencing, decking, and custom projects.",
        "breadcrumb": "Pine Lumber",
        "service_type": "Pine Lumber Supply",
        "content_title": "Quality Pine Lumber for Every Project",
        "intro": "Andrews Forestry & Construction supplies premium pine lumber throughout Douglas and the Ottawa Valley. Whether you need dimensional lumber for framing, rough-cut boards for rustic projects, or custom lengths for a specific build, we mill and deliver right to your site.",
        "intro2": "Our pine is sourced from local forests and processed on-site with our Wood-Mizer sawmill, giving you fresh, straight lumber at competitive prices without the big-box markup.",
        "scope": [
            ("Dimensional Pine Lumber", "2x4, 2x6, 2x8 and custom dimensions for framing, sheds, barns, and outbuildings."),
            ("Rough-Cut Pine Boards", "Live-edge and rough-sawn boards ideal for fencing, siding, furniture, and rustic interior finishes."),
            ("Custom Lengths & Quantities", "Order exactly what you need — no minimum big-box restrictions. We cut to your specifications."),
            ("Lumber Delivery", "We deliver pine lumber throughout Renfrew County and the greater Ottawa Valley region."),
        ],
        "why_title": "Why Choose Local Pine Lumber?",
        "why_text": "Pine is versatile, affordable, and readily available in Eastern Ontario. Buying locally milled pine means fresher wood, shorter lead times, and support for a family-owned Ottawa Valley business. Andrews handles everything from milling to delivery.",
        "indicators_title": "Popular Pine Uses",
        "indicators": ["Framing & construction", "Fencing & gate posts", "Decking & outdoor structures", "Barn & shed builds", "Interior trim & paneling"],
        "process": ["Discuss your lumber needs and dimensions.", "We mill your order on our Wood-Mizer.", "Quality check and stacking.", "Delivery to your site or pickup at Douglas."],
        "faqs": [
            ("What pine lumber sizes do you offer?", "We offer standard dimensional lumber (2x4 through 2x12) as well as custom widths and lengths. Contact us with your project specs for a quote."),
            ("Do you deliver pine lumber?", "Yes. We deliver throughout Douglas, Renfrew, Pembroke, and the surrounding Ottawa Valley. Delivery fees depend on distance and load size."),
            ("Can I pick up lumber at your Douglas location?", "Absolutely. Call ahead to confirm your order is ready and we'll have it staged for pickup."),
        ],
    },
    "cedar-lumber": {
        "title": "Cedar Lumber Douglas ON | Andrews Forestry & Construction",
        "description": "Premium cedar lumber for decking, fencing, and outdoor projects in Douglas and the Ottawa Valley. Call 613-433-6644.",
        "keywords": "cedar lumber Douglas ON, cedar decking Ottawa Valley, cedar fence boards Renfrew County",
        "h1": "Cedar Lumber in Douglas & the Ottawa Valley",
        "subtitle": "Natural rot-resistant cedar for decks, fences, saunas, and outdoor living spaces.",
        "breadcrumb": "Cedar Lumber",
        "service_type": "Cedar Lumber Supply",
        "content_title": "Premium Cedar for Outdoor & Specialty Projects",
        "intro": "Cedar is prized for its natural resistance to rot, insects, and weather — making it the top choice for decks, fences, pergolas, and outdoor structures in the Ottawa Valley climate. Andrews Forestry & Construction supplies cedar lumber milled to your specifications.",
        "intro2": "From fence boards and deck boards to posts and timbers, we provide cedar in the dimensions your project demands, with delivery available across Renfrew County.",
        "scope": [
            ("Cedar Deck Boards", "Smooth or rough-sawn deck boards in standard and custom widths for long-lasting outdoor surfaces."),
            ("Cedar Fence Boards & Posts", "Privacy fence boards, ranch rails, and sturdy posts for agricultural and residential fencing."),
            ("Cedar Timbers & Beams", "Structural and decorative timbers for pergolas, gazebos, and timber-frame accents."),
            ("Custom Cedar Milling", "Need a specific profile or dimension? Our Wood-Mizer handles custom cedar orders."),
        ],
        "why_title": "Why Cedar for Ottawa Valley Projects?",
        "why_text": "Eastern Ontario's freeze-thaw cycles punish outdoor wood. Cedar's natural oils protect against moisture and decay far better than pressure-treated alternatives — and it looks better doing it.",
        "indicators_title": "Popular Cedar Uses",
        "indicators": ["Decks & patios", "Privacy & farm fencing", "Pergolas & gazebos", "Sauna & hot tub surrounds", "Exterior trim & siding"],
        "process": ["Tell us your cedar project requirements.", "We select and mill premium cedar stock.", "Inspect for quality and grade.", "Deliver or stage for pickup in Douglas."],
        "faqs": [
            ("Is cedar better than pressure-treated for decks?", "Cedar offers superior natural rot resistance and a beautiful appearance without chemical treatment. It's ideal for decks, fences, and any outdoor application in our climate."),
            ("What cedar grades do you carry?", "We carry select and standard grades suitable for decking, fencing, and general construction. Ask about availability for specialty grades."),
            ("How far do you deliver cedar lumber?", "We deliver throughout the Ottawa Valley including Renfrew, Pembroke, Arnprior, and surrounding communities."),
        ],
    },
    "custom-sawmilling": {
        "title": "Custom Sawmilling Douglas ON | Andrews Forestry & Construction",
        "description": "Custom sawmilling with Wood-Mizer in Douglas, ON. Pine, cedar, and hardwood milling to your specs. Call 613-433-6644.",
        "keywords": "custom sawmilling Douglas ON, Wood-Mizer milling Ottawa Valley, portable sawmill Renfrew County",
        "h1": "Custom Sawmilling in Douglas & the Ottawa Valley",
        "subtitle": "On-site Wood-Mizer sawmilling — your logs, your dimensions, professionally milled.",
        "breadcrumb": "Custom Sawmilling",
        "service_type": "Custom Sawmilling",
        "content_title": "Professional Custom Milling on Our Wood-Mizer",
        "intro": "Have logs from your property or a recent harvest? Andrews Forestry & Construction offers custom sawmilling services using our Wood-Mizer portable sawmill. We turn your raw logs into usable lumber in the dimensions you need.",
        "intro2": "Whether it's a single tree from your woodlot or a truckload of logs, we mill pine, cedar, and select hardwoods with precision and care right here in Douglas.",
        "scope": [
            ("Log-to-Lumber Milling", "Bring your logs or have them delivered — we mill into boards, beams, or timbers to your specifications."),
            ("Live-Edge Slabs", "Beautiful live-edge slabs for tables, bar tops, mantels, and rustic furniture projects."),
            ("Custom Dimensions", "Any width, thickness, or length within our mill capacity. No standard-size limitations."),
            ("Kiln-Drying Referrals", "We can connect you with local kiln-drying services for furniture-grade lumber."),
        ],
        "why_title": "Why Custom Sawmilling?",
        "why_text": "Custom milling maximizes the value of your timber. Instead of selling raw logs at commodity prices, you get finished lumber tailored to your project — often at a fraction of retail cost.",
        "indicators_title": "Ideal For",
        "indicators": ["Property owners with standing timber", "Barn & outbuilding projects", "Furniture & woodworking", "Fence & deck material", "Land clearing salvage"],
        "process": ["Share your log specs and desired output.", "Schedule milling at our Douglas yard.", "We mill, stack, and sticker your lumber.", "Pickup or arrange delivery."],
        "faqs": [
            ("What is a Wood-Mizer sawmill?", "Wood-Mizer is a leading portable band sawmill known for precision cuts and minimal waste. Ours handles logs up to 36 inches in diameter."),
            ("Can you mill my logs on my property?", "Our primary milling operation is at our Douglas location. Contact us to discuss on-site milling for larger projects."),
            ("What species can you mill?", "We primarily mill pine and cedar, and can handle select hardwoods. Bring a sample or describe your logs for confirmation."),
        ],
    },
    "excavation": {
        "title": "Excavation Services Douglas ON | Andrews Forestry & Construction",
        "description": "Excavation services in Douglas and the Ottawa Valley. Land clearing, grading, trenching, and site prep. Call 613-433-6644.",
        "keywords": "excavation Douglas ON, land clearing Ottawa Valley, site preparation Renfrew County",
        "h1": "Excavation Services in Douglas & the Ottawa Valley",
        "subtitle": "Land clearing, grading, trenching, and site preparation for residential and agricultural projects.",
        "breadcrumb": "Excavation",
        "service_type": "Excavation Services",
        "content_title": "Reliable Excavation for Ottawa Valley Properties",
        "intro": "Andrews Forestry & Construction provides excavation services throughout Douglas and the Ottawa Valley. From land clearing and lot grading to trenching for utilities and driveway preparation, we have the equipment and experience to get your site ready.",
        "intro2": "As a family-owned operation, we take pride in showing up on time, doing the job right, and leaving your property clean and ready for the next phase of your project.",
        "scope": [
            ("Land Clearing", "Remove trees, stumps, brush, and debris to prepare raw land for building or agricultural use."),
            ("Grading & Leveling", "Proper site grading for foundations, driveways, lawns, and drainage management."),
            ("Trenching", "Utility trenches, drainage lines, water lines, and septic preparation."),
            ("Driveway & Road Prep", "Gravel driveways, access roads, and parking area preparation."),
        ],
        "why_title": "Why Hire Local for Excavation?",
        "why_text": "Ottawa Valley soil conditions vary widely — from rocky Canadian Shield to clay and sand. Local experience matters. Andrews knows the terrain and brings the right approach for Renfrew County properties.",
        "indicators_title": "Common Excavation Projects",
        "indicators": ["New home site prep", "Garage & outbuilding pads", "Driveway installation", "Land clearing for farming", "Drainage & ditching"],
        "process": ["Site visit and project assessment.", "Detailed quote with timeline.", "Excavation and grading work.", "Final grade and cleanup."],
        "faqs": [
            ("What excavation equipment do you use?", "We operate excavators and support equipment suited for residential and light commercial projects throughout the Ottawa Valley."),
            ("Do you handle land clearing and excavation together?", "Yes. We offer combined forestry and excavation services — clearing land and preparing the site in one coordinated project."),
            ("How do I get an excavation quote?", "Call 613-433-6644 or email andrewsfc@outlook.com. We'll visit your property in Douglas or the surrounding area for a free assessment."),
        ],
    },
    "construction": {
        "title": "Construction Services Douglas ON | Andrews Forestry & Construction",
        "description": "Construction services in Douglas and the Ottawa Valley. Garages, outbuildings, decks, and custom wood structures. Call 613-433-6644.",
        "keywords": "construction Douglas ON, garage builder Ottawa Valley, custom wood structures Renfrew County",
        "h1": "Construction Services in Douglas & the Ottawa Valley",
        "subtitle": "Garages, outbuildings, decks, and custom wood structures built with locally milled lumber.",
        "breadcrumb": "Construction",
        "service_type": "Construction Services",
        "content_title": "Built with Local Lumber, Built to Last",
        "intro": "Andrews Forestry & Construction builds garages, outbuildings, decks, and custom wood structures throughout the Ottawa Valley. Because we mill our own lumber, your project benefits from quality materials, competitive pricing, and a single accountable contractor.",
        "intro2": "From a simple storage shed to a full garage or covered deck, we handle design consultation, material supply, and construction with the same family-owned care we bring to every job.",
        "scope": [
            ("Garages & Outbuildings", "Single and multi-bay garages, workshops, storage sheds, and barns built to your specifications."),
            ("Decks & Outdoor Structures", "Cedar and pine decks, pergolas, covered porches, and outdoor living spaces."),
            ("Fencing & Gates", "Cedar and pine fence installation for residential and agricultural properties."),
            ("Custom Wood Structures", "Cabin shells, hunting camps, horse shelters, and other custom timber projects."),
        ],
        "why_title": "One Contractor, Lumber to Finish",
        "why_text": "Most builders buy lumber retail and mark it up. Andrews mills and builds — so you get better materials at better prices with one point of contact from start to finish.",
        "indicators_title": "Popular Construction Projects",
        "indicators": ["Detached garages", "Storage & garden sheds", "Cedar decks", "Farm fencing", "Cabin & camp builds"],
        "process": ["Consultation and project planning.", "Material selection from our mill stock.", "Construction and quality checks.", "Final walkthrough and handover."],
        "faqs": [
            ("Do you supply the lumber for construction projects?", "Yes. We mill pine and cedar on-site, so your build uses fresh, locally sourced lumber at competitive rates."),
            ("What areas do you build in?", "We serve Douglas and the entire Ottawa Valley including Renfrew, Pembroke, Arnprior, and surrounding communities."),
            ("Can you build from my plans?", "Absolutely. Bring your plans or describe your project and we'll provide a detailed quote."),
        ],
    },
}

AREAS_DATA = {
    "douglas": {"name": "Douglas", "desc": "Our home base in Renfrew County. Andrews Forestry & Construction is located in Douglas, ON — serving the local community with pine and cedar lumber, custom sawmilling, excavation, and construction."},
    "renfrew": {"name": "Renfrew", "desc": "Pine and cedar lumber delivery, custom sawmilling, and excavation services for Renfrew and surrounding townships."},
    "pembroke": {"name": "Pembroke", "desc": "Lumber supply, log delivery, and construction services for Pembroke and the Upper Ottawa Valley."},
    "eganville": {"name": "Eganville", "desc": "Custom milled lumber and excavation for Eganville area farms, cottages, and residential projects."},
    "cobden": {"name": "Cobden", "desc": "Locally milled pine and cedar, sawmilling, and site preparation for Cobden and Whitewater Region properties."},
    "arnprior": {"name": "Arnprior", "desc": "Lumber delivery, excavation, and construction for Arnprior homeowners and contractors."},
    "petawawa": {"name": "Petawawa", "desc": "Pine and cedar lumber, fencing, and outbuilding construction for Petawawa and CFB Petawawa area."},
    "beachburg": {"name": "Beachburg", "desc": "Forestry and construction services for Beachburg and the Cobden-Pembroke corridor."},
    "calabogie": {"name": "Calabogie", "desc": "Lumber, sawmilling, and construction for Calabogie cottages, camps, and year-round homes."},
    "killaloe": {"name": "Killaloe", "desc": "Custom lumber and excavation for Killaloe, Round Lake, and Madawaska Valley properties."},
}

BLOG_DATA = {
    "pine-vs-cedar-lumber": {
        "title": "Pine vs Cedar Lumber: Which Is Right for Your Project? | Andrews Forestry",
        "description": "Compare pine and cedar lumber for Ottawa Valley projects. Learn which wood works best for decks, fences, framing, and outdoor builds.",
        "h1": "Pine vs Cedar Lumber: Which Is Right for Your Project?",
        "subtitle": "A practical guide for Ottawa Valley homeowners and builders.",
        "content": """
        <p style="font-size: 1.05rem; line-height: 1.8; margin-bottom: 1.5rem; color: var(--text-secondary);">
          Choosing between pine and cedar is one of the first decisions you'll make for any wood project in the Ottawa Valley. Both are excellent local species — but they serve different purposes. Here's how to decide.
        </p>
        <h3 style="font-family: 'Cormorant Garamond', serif; font-size: 1.6rem; margin: 2rem 0 1rem;">Pine: Affordable and Versatile</h3>
        <p style="line-height: 1.8; margin-bottom: 1rem; color: var(--text-secondary);">
          Pine is the workhorse of construction lumber. It's affordable, easy to work with, and ideal for framing, sheds, barns, interior projects, and fencing where cost matters. At Andrews, we mill dimensional pine in custom lengths right here in Douglas.
        </p>
        <h3 style="font-family: 'Cormorant Garamond', serif; font-size: 1.6rem; margin: 2rem 0 1rem;">Cedar: Built for the Outdoors</h3>
        <p style="line-height: 1.8; margin-bottom: 1rem; color: var(--text-secondary);">
          Cedar costs more upfront but pays off in outdoor applications. Its natural oils resist rot, insects, and moisture — critical in our freeze-thaw climate. Use cedar for decks, fences, pergolas, and any structure exposed to weather year-round.
        </p>
        <h3 style="font-family: 'Cormorant Garamond', serif; font-size: 1.6rem; margin: 2rem 0 1rem;">Quick Decision Guide</h3>
        <ul style="line-height: 1.8; margin-bottom: 1.5rem; color: var(--text-secondary); padding-left: 1.5rem;">
          <li><strong>Framing & sheds:</strong> Pine</li>
          <li><strong>Decks & fences:</strong> Cedar</li>
          <li><strong>Interior trim:</strong> Either — pine for budget, cedar for character</li>
          <li><strong>Outdoor structures:</strong> Cedar</li>
        </ul>
        <p style="line-height: 1.8; color: var(--text-secondary);">
          Not sure which to choose? Call Andrews at 613-433-6644. We'll help you pick the right lumber for your project and budget.
        </p>
        """,
    },
    "why-custom-sawmilling": {
        "title": "Why Custom Sawmilling Makes Sense | Andrews Forestry & Construction",
        "description": "Learn why custom sawmilling with a Wood-Mizer saves money and gives you better lumber for Ottawa Valley projects.",
        "h1": "Why Custom Sawmilling Makes Sense for Your Project",
        "subtitle": "Get more value from your timber with on-site Wood-Mizer milling in Douglas, ON.",
        "content": """
        <p style="font-size: 1.05rem; line-height: 1.8; margin-bottom: 1.5rem; color: var(--text-secondary);">
          If you have logs — from land clearing, storm damage, or a woodlot harvest — custom sawmilling turns raw timber into usable lumber at a fraction of retail cost. Here's why Ottawa Valley property owners choose Andrews for milling.
        </p>
        <h3 style="font-family: 'Cormorant Garamond', serif; font-size: 1.6rem; margin: 2rem 0 1rem;">1. You Control the Dimensions</h3>
        <p style="line-height: 1.8; margin-bottom: 1rem; color: var(--text-secondary);">
          Big-box lumber comes in standard sizes. Our Wood-Mizer cuts exactly what you need — custom widths for wide-plank flooring, extra-thick timbers for a timber-frame accent, or live-edge slabs for a dining table.
        </p>
        <h3 style="font-family: 'Cormorant Garamond', serif; font-size: 1.6rem; margin: 2rem 0 1rem;">2. Significant Cost Savings</h3>
        <p style="line-height: 1.8; margin-bottom: 1rem; color: var(--text-secondary);">
          Retail lumber markup is substantial. When you mill your own logs — or buy logs locally and have us mill them — you typically save 40-60% compared to store-bought dimensional lumber.
        </p>
        <h3 style="font-family: 'Cormorant Garamond', serif; font-size: 1.6rem; margin: 2rem 0 1rem;">3. Fresh, Local Wood</h3>
        <p style="line-height: 1.8; margin-bottom: 1rem; color: var(--text-secondary);">
          Lumber shipped from hundreds of kilometres away has already started drying unevenly. Fresh-milled local pine and cedar is straighter, easier to work, and better suited to our climate.
        </p>
        <p style="line-height: 1.8; color: var(--text-secondary);">
          Ready to mill? Contact Andrews Forestry & Construction at 613-433-6644 or andrewsfc@outlook.com to schedule milling at our Douglas yard.
        </p>
        """,
    },
}


def collect_html_files():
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


def apply_replacements(content, replacements):
    for old, new in replacements:
        content = content.replace(old, new)
    return content


def extract_block(html, start_marker, end_marker):
    if start_marker not in html:
        return ""
    part = html.split(start_marker, 1)[1]
    if end_marker in part:
        return start_marker + part.split(end_marker, 1)[0]
    return start_marker + part


def get_template_parts():
    with open(os.path.join(ROOT, "contact", "index.html"), encoding="utf-8") as f:
        template = f.read()
    template = apply_replacements(template, THEME_REPLACEMENTS)
    template = apply_replacements(template, BRANDING_REPLACEMENTS)
    head_end = template.split("</head>")[0]
    # strip page-specific head meta
    head_base = re.sub(r"<title>.*?</title>", "", head_end, flags=re.DOTALL)
    head_base = re.sub(r'<meta name="description"[^>]+>', "", head_base)
    head_base = re.sub(r'<meta name="keywords"[^>]+>', "", head_base)
    head_base = re.sub(r'<link rel="canonical"[^>]+>', "", head_base)
    head_base = re.sub(r'<script type="application/ld\+json">.*?</script>', "", head_base, flags=re.DOTALL)
    nav = extract_block(template, "<!-- ========== NAV ========== -->", "<!-- ========== MOBILE FAB ========== -->")
    contact = extract_block(template, "<!-- ========== CONTACT & QUOTE FORM ========== -->", "<!-- ========== FOOTER ========== -->")
    footer = extract_block(template, "<!-- ========== FOOTER ========== -->", "<script>")
    scripts = "<script>" + template.split("<script>", 1)[-1]
    scripts = re.sub(r'<!-- Chat Widget -->.*?</script>\s*', '', scripts, flags=re.DOTALL)
    scripts = re.sub(r'<script src="https://widgets\.leadconnectorhq\.com.*?</script>\s*', '', scripts, flags=re.DOTALL)
    scripts = re.sub(r'<script src="https://link\.msgsndr\.com.*?</script>\s*', '', scripts, flags=re.DOTALL)
    return head_base, nav, contact, footer, scripts


NATIVE_CTA = """
      <div class="reveal reveal-delay-1" style="padding:2.5rem;border:1px solid var(--border);background:var(--dark-surface);border-radius:12px;text-align:center;">
        <p class="overline" style="margin-bottom:1rem">Get Started</p>
        <h3 class="display display-sm" style="margin-bottom:1.5rem;color:var(--white);">Request a Quote Today</h3>
        <p style="color:var(--text-secondary);margin-bottom:2rem;line-height:1.7;">Call or email us with your project details. We respond to all inquiries promptly.</p>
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


def replace_ghl_embeds(content):
    content = re.sub(
        r'<!-- START GHL EMBED -->.*?<!-- END GHL EMBED -->',
        NATIVE_CTA.strip(),
        content,
        flags=re.DOTALL,
    )
    content = re.sub(
        r'<iframe[^>]*leadconnectorhq[^>]*>.*?</iframe>',
        NATIVE_CTA.strip(),
        content,
        flags=re.DOTALL,
    )
    content = re.sub(r'<script src="https://link\.msgsndr\.com[^"]*"></script>\s*', '', content)
    content = re.sub(
        r'<!-- Chat Widget -->.*?</script>\s*',
        '',
        content,
        flags=re.DOTALL,
    )
    content = re.sub(
        r'<script src="https://widgets\.leadconnectorhq\.com[^"]*"[^>]*></script>\s*',
        '',
        content,
    )
    return content


def scope_html(items):
    lis = []
    for title, desc in items:
        lis.append(f"""              <li style="border-left: 3px solid var(--gold); padding-left: 1.5rem;">
                <strong style="display: block; font-size: 1.1rem; margin-bottom: 0.25rem; color: var(--white);">{title}</strong>
                <span style="color: var(--text-secondary);">{desc}</span>
              </li>""")
    return "\n".join(lis)


def faq_schema(faqs):
    entities = []
    for q, a in faqs:
        entities.append(f"""    {{
      "@type": "Question",
      "name": "{q}",
      "acceptedAnswer": {{
        "@type": "Answer",
        "text": "{a}"
      }}
    }}""")
    return ",\n".join(entities)


def build_service_page(slug, data, head_base, nav, contact, footer, scripts):
    faq_json = faq_schema(data["faqs"])
    head = head_base + f"""
<title>{data['title']}</title>
<meta name="description" content="{data['description']}">
<meta name="keywords" content="{data['keywords']}">
<link rel="canonical" href="https://{DOMAIN}/services/{slug}/" />
<script type="application/ld+json">
[
  {{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "{data['service_type']}",
  "provider": {{
    "@type": "LocalBusiness",
    "name": "Andrews Forestry & Construction",
    "telephone": "+1-613-433-6644"
  }},
  "areaServed": {{
    "@type": "City",
    "name": "Douglas"
  }},
  "description": "{data['subtitle']}"
}},
  {{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
{faq_json}
  ]
}}
]
</script>
</head>
<body>
"""
    hero = f"""
<!-- ========== PAGE HERO ========== -->
<section id="page-hero" style="padding-top: 10rem; padding-bottom: 5rem; background: var(--near-black); border-bottom: 1px solid var(--border); position: relative; overflow: hidden; color: #ffffff !important;">
  <div class="hero-bg" aria-hidden="true" style="background: linear-gradient(135deg, #1a3d22 0%, #2f6b3a 50%, #1a2e1a 100%); opacity: 1; position: absolute; inset: 0;"></div>
  <div class="container" style="position: relative; z-index: 2;">
    <div style="margin-bottom: 1.5rem;">
      <span class="overline"><a href="/" style="color: var(--gold); text-decoration: none;">Home</a> → <a href="/services/{slug}/" style="color: var(--white); text-decoration: none;">{data['breadcrumb']}</a></span>
    </div>
    <h1 class="display display-md" style="margin-bottom: 1.5rem; color: #ffffff !important;">{data['h1']}</h1>
    <p style="color: rgba(255, 255, 255, 0.85); max-width: 600px; font-size: 1.1rem; line-height: 1.7;">{data['subtitle']}</p>
  </div>
</section>

<!-- ========== PAGE CONTENT ========== -->
<section id="page-content" style="background: #ffffff; padding: 6rem 0; color: #0f172a;">
  <div class="container">
        <div style="display: grid; grid-template-columns: 2fr 1fr; gap: 4rem; align-items: start;">
          <div>
            <h2 class="display display-sm" style="margin-bottom: 1.5rem;">{data['content_title']}</h2>
            <p style="font-size: 1.05rem; line-height: 1.8; margin-bottom: 1.5rem; color: var(--text-secondary);">{data['intro']}</p>
            <p style="font-size: 1rem; line-height: 1.8; margin-bottom: 2rem; color: var(--text-secondary);">{data['intro2']}</p>
            <h3 class="display display-sm" style="margin-bottom: 1.25rem; font-size: 1.8rem;">What We Offer</h3>
            <ul style="list-style: none; padding: 0; display: flex; flex-direction: column; gap: 1.5rem; margin-bottom: 3rem;">
{scope_html(data['scope'])}
            </ul>
            <h3 class="display display-sm" style="margin-bottom: 1.25rem; font-size: 1.8rem;">{data['why_title']}</h3>
            <p style="line-height: 1.8; margin-bottom: 1.5rem; color: var(--text-secondary);">{data['why_text']}</p>
          </div>
          <div style="background: var(--dark-surface); padding: 2.5rem; border-radius: 12px; border: 1px solid var(--border);">
            <h4 class="display display-sm" style="font-size: 1.4rem; margin-bottom: 1rem; color: var(--white);">{data['indicators_title']}</h4>
            <ul style="list-style: none; padding: 0; display: flex; flex-direction: column; gap: 1rem; font-size: 0.9rem; color: var(--text-secondary); margin-bottom: 2rem;">
              {''.join(f'<li style="display: flex; gap: 0.5rem; align-items: start;"><span style="color: var(--gold);">✓</span> {i}</li>' for i in data['indicators'])}
            </ul>
            <h4 class="display display-sm" style="font-size: 1.4rem; margin-bottom: 1rem; color: var(--white);">Our Process</h4>
            <ol style="padding-left: 1.2rem; color: var(--text-secondary); font-size: 0.9rem; line-height: 1.8;">
              {''.join(f'<li style="margin-bottom: 0.5rem;">{p}</li>' for p in data['process'])}
            </ol>
          </div>
        </div>
  </div>
</section>
"""
    # Update footer service links in footer block
    f = footer
    f = f.replace("/services/building-envelope/", "/services/pine-lumber/")
    f = f.replace("/services/balcony-restoration/", "/services/cedar-lumber/")
    f = f.replace("/services/masonry-repair/", "/services/custom-sawmilling/")
    f = f.replace("/services/parking-garage-restoration/", "/services/excavation/")
    f = f.replace("/services/maintenance-programs/", "/services/construction/")
    f = f.replace("Building Envelope", "Pine Lumber")
    f = f.replace("Balcony Restoration", "Cedar Lumber")
    f = f.replace("Masonry Repair", "Custom Sawmilling")
    f = f.replace("Parking Garage", "Excavation")
    f = f.replace("Maintenance Programs", "Construction")
    c = replace_ghl_embeds(contact)
    return head + nav + "\n" + hero + c + "\n" + f + scripts


def build_area_page(slug, data, head_base, nav, contact, footer, scripts):
    head = head_base + f"""
<title>Lumber & Excavation {data['name']} ON | Andrews Forestry & Construction</title>
<meta name="description" content="Pine and cedar lumber, custom sawmilling, excavation and construction in {data['name']}, ON. Call 613-433-6644.">
<meta name="keywords" content="lumber {data['name']} ON, excavation {data['name']}, sawmilling Ottawa Valley">
<link rel="canonical" href="https://{DOMAIN}/areas/{slug}/" />
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Andrews Forestry & Construction",
  "telephone": "+1-613-433-6644",
  "address": {{
    "@type": "PostalAddress",
    "addressLocality": "Douglas",
    "addressRegion": "ON",
    "addressCountry": "CA"
  }},
  "areaServed": {{
    "@type": "City",
    "name": "{data['name']}"
  }}
}}
</script>
</head>
<body>
"""
    hero = f"""
<!-- ========== PAGE HERO ========== -->
<section id="page-hero" style="padding-top: 10rem; padding-bottom: 5rem; background: var(--near-black); border-bottom: 1px solid var(--border); position: relative; overflow: hidden; color: #ffffff !important;">
  <div class="hero-bg" aria-hidden="true" style="background: linear-gradient(135deg, #1a3d22 0%, #2f6b3a 50%, #1a2e1a 100%); opacity: 1; position: absolute; inset: 0;"></div>
  <div class="container" style="position: relative; z-index: 2;">
    <div style="margin-bottom: 1.5rem;">
      <span class="overline"><a href="/" style="color: var(--gold); text-decoration: none;">Home</a> → <a href="/areas/{slug}/" style="color: var(--white); text-decoration: none;">{data['name']}</a></span>
    </div>
    <h1 class="display display-md" style="margin-bottom: 1.5rem; color: #ffffff !important;">Lumber & Excavation Services in {data['name']}</h1>
    <p style="color: rgba(255, 255, 255, 0.85); max-width: 600px; font-size: 1.1rem; line-height: 1.7;">{data['desc']}</p>
  </div>
</section>

<!-- ========== PAGE CONTENT ========== -->
<section id="page-content" style="background: #ffffff; padding: 6rem 0; color: #0f172a;">
  <div class="container">
    <div style="display: grid; grid-template-columns: 2fr 1fr; gap: 4rem; align-items: start;">
      <div>
        <p style="font-size: 1.1rem; line-height: 1.8; margin-bottom: 1.5rem; color: var(--text-secondary);">
          Andrews Forestry & Construction proudly serves {data['name']} and the surrounding Ottawa Valley with pine and cedar lumber, custom sawmilling on our Wood-Mizer, excavation, and construction services.
        </p>
        <p style="font-size: 1rem; line-height: 1.8; margin-bottom: 2rem; color: var(--text-secondary);">
          Based in Douglas, ON, we deliver quality locally milled lumber and reliable excavation work to homeowners, farmers, and contractors throughout Renfrew County and beyond.
        </p>
        <h3 class="display display-sm" style="font-size: 1.8rem; margin-bottom: 1rem;">Services in {data['name']}</h3>
        <ul style="list-style: none; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-bottom: 3rem;">
          <li style="border: 1px solid var(--border); padding: 1.5rem; border-radius: 8px;">
            <strong style="display: block; margin-bottom: 0.5rem; color: var(--white);"><a href="/services/pine-lumber/" style="color: var(--white); text-decoration: none; border-bottom: 1px solid var(--gold);">Pine Lumber</a></strong>
            <span style="font-size: 0.85rem; color: var(--text-secondary);">Dimensional and rough-cut pine for construction and fencing.</span>
          </li>
          <li style="border: 1px solid var(--border); padding: 1.5rem; border-radius: 8px;">
            <strong style="display: block; margin-bottom: 0.5rem; color: var(--white);"><a href="/services/cedar-lumber/" style="color: var(--white); text-decoration: none; border-bottom: 1px solid var(--gold);">Cedar Lumber</a></strong>
            <span style="font-size: 0.85rem; color: var(--text-secondary);">Deck boards, fence boards, and outdoor cedar products.</span>
          </li>
          <li style="border: 1px solid var(--border); padding: 1.5rem; border-radius: 8px;">
            <strong style="display: block; margin-bottom: 0.5rem; color: var(--white);"><a href="/services/custom-sawmilling/" style="color: var(--white); text-decoration: none; border-bottom: 1px solid var(--gold);">Custom Sawmilling</a></strong>
            <span style="font-size: 0.85rem; color: var(--text-secondary);">Wood-Mizer milling to your exact specifications.</span>
          </li>
          <li style="border: 1px solid var(--border); padding: 1.5rem; border-radius: 8px;">
            <strong style="display: block; margin-bottom: 0.5rem; color: var(--white);"><a href="/services/excavation/" style="color: var(--white); text-decoration: none; border-bottom: 1px solid var(--gold);">Excavation</a></strong>
            <span style="font-size: 0.85rem; color: var(--text-secondary);">Land clearing, grading, trenching, and site prep.</span>
          </li>
        </ul>
        <a href="/contact/" class="btn-primary">Get a Quote for {data['name']} →</a>
      </div>
      <div style="background: var(--dark-surface); padding: 2.5rem; border-radius: 12px; border: 1px solid var(--border);">
        <h4 class="display display-sm" style="font-size: 1.4rem; margin-bottom: 1rem; color: var(--white);">Contact Andrews</h4>
        <p style="font-size: 0.9rem; color: var(--text-secondary); line-height: 1.8; margin-bottom: 1.5rem;">Serving {data['name']} from our Douglas, ON location.</p>
        <a href="tel:+16134336644" style="color: var(--gold); text-decoration: none; font-size: 1.2rem; font-weight: 500; display: block; margin-bottom: 0.5rem;">613-433-6644</a>
        <a href="mailto:andrewsfc@outlook.com" style="color: var(--text-secondary); text-decoration: none; font-size: 0.9rem;">andrewsfc@outlook.com</a>
      </div>
    </div>
  </div>
</section>
"""
    f = footer.replace("/services/building-envelope/", "/services/pine-lumber/")
    f = f.replace("/services/balcony-restoration/", "/services/cedar-lumber/")
    f = f.replace("/services/masonry-repair/", "/services/custom-sawmilling/")
    f = f.replace("/services/parking-garage-restoration/", "/services/excavation/")
    f = f.replace("/services/maintenance-programs/", "/services/construction/")
    f = f.replace("Building Envelope", "Pine Lumber")
    f = f.replace("Balcony Restoration", "Cedar Lumber")
    f = f.replace("Masonry Repair", "Custom Sawmilling")
    f = f.replace("Parking Garage", "Excavation")
    f = f.replace("Maintenance Programs", "Construction")
    c = replace_ghl_embeds(contact)
    return head + nav + "\n" + hero + c + "\n" + f + scripts


def rename_directories():
    for old, new in SERVICE_RENAMES.items():
        old_path = os.path.join(ROOT, "services", old)
        new_path = os.path.join(ROOT, "services", new)
        if os.path.isdir(old_path) and not os.path.exists(new_path):
            shutil.move(old_path, new_path)
    for old, new in AREA_RENAMES.items():
        old_path = os.path.join(ROOT, "areas", old)
        new_path = os.path.join(ROOT, "areas", new)
        if os.path.isdir(old_path) and not os.path.exists(new_path):
            shutil.move(old_path, new_path)
    for old, new in BLOG_RENAMES.items():
        old_path = os.path.join(ROOT, "blog", old)
        new_path = os.path.join(ROOT, "blog", new)
        if os.path.isdir(old_path) and not os.path.exists(new_path):
            shutil.move(old_path, new_path)


def apply_theme_and_branding():
    for path in collect_html_files():
        with open(path, encoding="utf-8") as f:
            content = f.read()
        content = apply_replacements(content, THEME_REPLACEMENTS)
        content = apply_replacements(content, BRANDING_REPLACEMENTS)
        content = replace_ghl_embeds(content)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)


def generate_service_pages():
    head_base, nav, contact, footer, scripts = get_template_parts()
    for slug, data in SERVICES_DATA.items():
        page_dir = os.path.join(ROOT, "services", slug)
        os.makedirs(page_dir, exist_ok=True)
        html = build_service_page(slug, data, head_base, nav, contact, footer, scripts)
        with open(os.path.join(page_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)


def generate_area_pages():
    head_base, nav, contact, footer, scripts = get_template_parts()
    for slug, data in AREAS_DATA.items():
        page_dir = os.path.join(ROOT, "areas", slug)
        os.makedirs(page_dir, exist_ok=True)
        html = build_area_page(slug, data, head_base, nav, contact, footer, scripts)
        with open(os.path.join(page_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)


def build_blog_post(slug, data, head_base, nav, contact, footer, scripts):
    head = head_base + f"""
<title>{data['title']}</title>
<meta name="description" content="{data['description']}">
<link rel="canonical" href="https://{DOMAIN}/blog/{slug}/" />
</head>
<body>
"""
    hero = f"""
<!-- ========== PAGE HERO ========== -->
<section id="page-hero" style="padding-top: 10rem; padding-bottom: 5rem; background: var(--near-black); border-bottom: 1px solid var(--border); position: relative; overflow: hidden; color: #ffffff !important;">
  <div class="hero-bg" aria-hidden="true" style="background: linear-gradient(135deg, #1a3d22 0%, #2f6b3a 50%, #1a2e1a 100%); opacity: 1; position: absolute; inset: 0;"></div>
  <div class="container" style="position: relative; z-index: 2;">
    <div style="margin-bottom: 1.5rem;">
      <span class="overline"><a href="/" style="color: var(--gold); text-decoration: none;">Home</a> → <a href="/blog/" style="color: var(--gold); text-decoration: none;">Blog</a> → <span style="color: var(--white);">{data['h1'][:40]}...</span></span>
    </div>
    <h1 class="display display-md" style="margin-bottom: 1.5rem; color: #ffffff !important;">{data['h1']}</h1>
    <p style="color: rgba(255, 255, 255, 0.85); max-width: 600px; font-size: 1.1rem; line-height: 1.7;">{data['subtitle']}</p>
  </div>
</section>
<section id="page-content" style="background: #ffffff; padding: 6rem 0; color: #0f172a;">
  <div class="container" style="max-width: 800px;">
    {data['content']}
  </div>
</section>
"""
    f = footer.replace("/services/building-envelope/", "/services/pine-lumber/")
    f = f.replace("/services/balcony-restoration/", "/services/cedar-lumber/")
    f = f.replace("/services/masonry-repair/", "/services/custom-sawmilling/")
    f = f.replace("/services/parking-garage-restoration/", "/services/excavation/")
    f = f.replace("/services/maintenance-programs/", "/services/construction/")
    f = f.replace("Building Envelope", "Pine Lumber")
    f = f.replace("Balcony Restoration", "Cedar Lumber")
    f = f.replace("Masonry Repair", "Custom Sawmilling")
    f = f.replace("Parking Garage", "Excavation")
    f = f.replace("Maintenance Programs", "Construction")
    c = replace_ghl_embeds(contact)
    return head + nav + hero + c + f + scripts


def generate_blog_pages():
    head_base, nav, contact, footer, scripts = get_template_parts()
    for slug, data in BLOG_DATA.items():
        page_dir = os.path.join(ROOT, "blog", slug)
        os.makedirs(page_dir, exist_ok=True)
        html = build_blog_post(slug, data, head_base, nav, contact, footer, scripts)
        with open(os.path.join(page_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)

    blog_index = f"""<!-- blog cards section placeholder -->
"""
    with open(os.path.join(ROOT, "blog", "index.html"), encoding="utf-8") as f:
        content = f.read()
    # rewrite blog index cards
    cards = """
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2rem; margin-top: 3rem;">
      <a href="/blog/pine-vs-cedar-lumber/" style="text-decoration: none; border: 1px solid var(--border); border-radius: 12px; overflow: hidden; transition: transform 0.3s; display: block;">
        <div style="height: 180px; background: linear-gradient(135deg, #1a3d22, #2f6b3a);"></div>
        <div style="padding: 1.5rem;">
          <p class="overline" style="margin-bottom: 0.5rem;">Lumber Guide</p>
          <h3 style="font-family: 'Cormorant Garamond', serif; font-size: 1.4rem; color: var(--white); margin-bottom: 0.5rem;">Pine vs Cedar Lumber</h3>
          <p style="font-size: 0.85rem; color: var(--text-secondary);">Which wood is right for your Ottawa Valley project?</p>
        </div>
      </a>
      <a href="/blog/why-custom-sawmilling/" style="text-decoration: none; border: 1px solid var(--border); border-radius: 12px; overflow: hidden; transition: transform 0.3s; display: block;">
        <div style="height: 180px; background: linear-gradient(135deg, #1a3d22, #3f8a4a);"></div>
        <div style="padding: 1.5rem;">
          <p class="overline" style="margin-bottom: 0.5rem;">Sawmilling</p>
          <h3 style="font-family: 'Cormorant Garamond', serif; font-size: 1.4rem; color: var(--white); margin-bottom: 0.5rem;">Why Custom Sawmilling Makes Sense</h3>
          <p style="font-size: 0.85rem; color: var(--text-secondary);">Save money and get better lumber with on-site milling.</p>
        </div>
      </a>
    </div>
"""
    if "<!-- ========== PAGE CONTENT ========== -->" in content:
        parts = content.split("<!-- ========== PAGE CONTENT ========== -->", 1)
        end_section = parts[1].split("</section>", 1)
        new_content = parts[0] + "<!-- ========== PAGE CONTENT ========== -->" + end_section[0].split("<div", 1)[0] + cards + "\n  </div>\n</section>" + end_section[1]
        # simpler: replace page content inner
        content = re.sub(
            r'(<!-- ========== PAGE CONTENT ========== -->.*?<div class="container">).*?(</div>\s*</section>)',
            r'\1' + cards + r'\2',
            content,
            count=1,
            flags=re.DOTALL,
        )
    content = apply_replacements(content, THEME_REPLACEMENTS)
    content = apply_replacements(content, BRANDING_REPLACEMENTS)
    content = content.replace("Building Restoration Blog", "Forestry & Lumber Blog")
    content = content.replace("building restoration insights", "forestry and lumber insights")
    content = content.replace("building restoration tips", "lumber and sawmilling tips")
    with open(os.path.join(ROOT, "blog", "index.html"), "w", encoding="utf-8") as f:
        f.write(content)


def write_sitemap():
    urls = [
        ("/", "weekly", "1.0"),
        ("/about/", "monthly", "0.8"),
        ("/contact/", "monthly", "0.8"),
        ("/blog/", "monthly", "0.8"),
    ]
    for slug in BLOG_DATA:
        urls.append((f"/blog/{slug}/", "monthly", "0.7"))
    for slug in SERVICES_DATA:
        urls.append((f"/services/{slug}/", "monthly", "0.8"))
    for slug in AREAS_DATA:
        urls.append((f"/areas/{slug}/", "monthly", "0.7"))

    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, freq, pri in urls:
        lines.append("  <url>")
        lines.append(f"    <loc>https://{DOMAIN}{loc}</loc>")
        lines.append(f"    <changefreq>{freq}</changefreq>")
        lines.append(f"    <priority>{pri}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: https://{DOMAIN}/sitemap.xml\n")


if __name__ == "__main__":
    print("Renaming directories...")
    rename_directories()
    print("Applying theme and branding...")
    apply_theme_and_branding()
    print("Generating service pages...")
    generate_service_pages()
    print("Generating area pages...")
    generate_area_pages()
    print("Generating blog pages...")
    generate_blog_pages()
    print("Writing sitemap and robots...")
    write_sitemap()
    print("Done. Run homepage rewrite separately.")
