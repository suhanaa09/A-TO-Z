def get_navbar():
    return """
<nav class="navbar">
    <div class="nav-logo">A<span>TO</span>Z <span>FORWARD</span></div>
    <div class="nav-links">
        <a class="nav-link" href="#services">Services</a>
        <a class="nav-link" href="#why-us">Why Us</a>
        <a class="nav-link" href="#process">Process</a>
        <a class="nav-link" href="#contact">Contact</a>
        <a class="nav-link nav-cta" href="#quote">Get a Quote</a>
    </div>
</nav>
"""

def get_hero():
    return """
<section class="hero" id="home">
    <div class="hero-grid-bg"></div>
    <div class="hero-glow"></div>
    <div class="hero-glow2"></div>
    <div class="hero-content">
        <div class="hero-badge fade-up fade-up-1">🌐 &nbsp; Global Logistics Partner</div>
        <h1 class="hero-title fade-up fade-up-2">
            MOVE<br>
            <span class="accent">ANYTHING</span><br>
            <span class="stroke">ANYWHERE</span>
        </h1>
        <p class="hero-sub fade-up fade-up-3">
            A to Z Forward — your end-to-end logistics partner for Air Freight, Sea Freight,
            Road Transport, Warehousing, and Customs Clearance. Trusted by businesses across the globe.
        </p>
        <div class="hero-btns fade-up fade-up-4">
            <a class="btn-primary" href="#quote">Get a Free Quote</a>
            <a class="btn-outline" href="#services">Our Services</a>
        </div>
    </div>
</section>
"""

def get_stats():
    return """
<div class="stats-bar">
    <div class="stat-item">
        <div class="stat-num">500+</div>
        <div class="stat-label">Clients Served</div>
    </div>
    <div class="stat-item">
        <div class="stat-num">50+</div>
        <div class="stat-label">Countries Covered</div>
    </div>
    <div class="stat-item">
        <div class="stat-num">10K+</div>
        <div class="stat-label">Shipments Handled</div>
    </div>
    <div class="stat-item">
        <div class="stat-num">15+</div>
        <div class="stat-label">Years Experience</div>
    </div>
    <div class="stat-item">
        <div class="stat-num">99%</div>
        <div class="stat-label">On-Time Delivery</div>
    </div>
</div>
"""

def get_services():
    return """
<section class="section" id="services">
    <div class="section-tag">What We Do</div>
    <h2 class="section-title">End-to-End <span class="accent">Logistics</span> Solutions</h2>
    <p class="section-sub">From a single parcel to full container loads — we handle every link in your supply chain with precision and care.</p>

    <div class="services-grid">
        <div class="service-card">
            <span class="service-icon">✈️</span>
            <div class="service-name">Air Freight</div>
            <p class="service-desc">Fast, reliable air cargo services for time-sensitive shipments. We partner with leading airlines for global coverage with guaranteed transit times.</p>
            <div class="service-tags">
                <span class="service-tag">Express</span>
                <span class="service-tag">Charter</span>
                <span class="service-tag">Consolidation</span>
            </div>
        </div>
        <div class="service-card">
            <span class="service-icon">🚢</span>
            <div class="service-name">Sea Freight</div>
            <p class="service-desc">Cost-effective ocean freight for large shipments. Full container load (FCL) and less-than-container load (LCL) options for all cargo types.</p>
            <div class="service-tags">
                <span class="service-tag">FCL</span>
                <span class="service-tag">LCL</span>
                <span class="service-tag">RoRo</span>
            </div>
        </div>
        <div class="service-card">
            <span class="service-icon">🚛</span>
            <div class="service-name">Road Transport</div>
            <p class="service-desc">Flexible door-to-door road transport solutions across domestic and cross-border routes. GPS-tracked fleet with experienced drivers.</p>
            <div class="service-tags">
                <span class="service-tag">FTL</span>
                <span class="service-tag">LTL</span>
                <span class="service-tag">Last Mile</span>
            </div>
        </div>
        <div class="service-card">
            <span class="service-icon">🏭</span>
            <div class="service-name">Warehousing</div>
            <p class="service-desc">Secure, modern warehousing facilities with advanced inventory management. Short and long-term storage with pick, pack, and distribution services.</p>
            <div class="service-tags">
                <span class="service-tag">Temperature Ctrl</span>
                <span class="service-tag">Bonded</span>
                <span class="service-tag">3PL</span>
            </div>
        </div>
        <div class="service-card">
            <span class="service-icon">📋</span>
            <div class="service-name">Customs Clearance</div>
            <p class="service-desc">Expert customs brokerage to ensure smooth, compliant clearance at every port. We handle all documentation and regulatory requirements.</p>
            <div class="service-tags">
                <span class="service-tag">Import</span>
                <span class="service-tag">Export</span>
                <span class="service-tag">Transit</span>
            </div>
        </div>
        <div class="service-card">
            <span class="service-icon">📦</span>
            <div class="service-name">Supply Chain</div>
            <p class="service-desc">End-to-end supply chain management and consulting. We optimize your logistics operations for maximum efficiency and minimum cost.</p>
            <div class="service-tags">
                <span class="service-tag">Consulting</span>
                <span class="service-tag">Optimization</span>
                <span class="service-tag">Analytics</span>
            </div>
        </div>
    </div>
</section>
"""

def get_why_us():
    return """
<section class="section section-alt" id="why-us">
    <div class="section-tag">Why Choose Us</div>
    <h2 class="section-title">The <span class="accent">A to Z Forward</span> Advantage</h2>
    <p class="section-sub">We don't just move cargo — we deliver peace of mind. Here's what sets us apart from the rest.</p>

    <div class="why-grid">
        <div class="why-card">
            <div class="why-num">01</div>
            <div class="why-title">Real-Time Tracking</div>
            <p class="why-desc">Full visibility into your shipment at every stage. Live GPS tracking, milestone notifications, and a dedicated tracking portal.</p>
        </div>
        <div class="why-card">
            <div class="why-num">02</div>
            <div class="why-title">Dedicated Account Manager</div>
            <p class="why-desc">A single point of contact who knows your business. Available 24/7 to handle queries, changes, and emergencies.</p>
        </div>
        <div class="why-card">
            <div class="why-num">03</div>
            <div class="why-title">Competitive Pricing</div>
            <p class="why-desc">Transparent, all-inclusive pricing with no hidden fees. We leverage our global network to get you the best rates.</p>
        </div>
        <div class="why-card">
            <div class="why-num">04</div>
            <div class="why-title">Compliance Experts</div>
            <p class="why-desc">Our customs and compliance team ensures zero delays at borders. We stay updated on all international trade regulations.</p>
        </div>
        <div class="why-card">
            <div class="why-num">05</div>
            <div class="why-title">15+ Years of Expertise</div>
            <p class="why-desc">Over a decade of experience handling diverse cargo across industries — from pharma and automotive to retail and electronics.</p>
        </div>
        <div class="why-card">
            <div class="why-num">06</div>
            <div class="why-title">Global Network</div>
            <p class="why-desc">Partnerships with top carriers and agents in 50+ countries ensure your cargo reaches any destination reliably and on time.</p>
        </div>
    </div>
</section>
"""

def get_process():
    return """
<section class="section" id="process">
    <div class="section-tag">How It Works</div>
    <h2 class="section-title">Simple. <span class="accent">Streamlined.</span> Delivered.</h2>
    <p class="section-sub">From inquiry to delivery, our process is designed to be transparent and hassle-free.</p>

    <div class="process-steps">
        <div class="process-step">
            <div class="step-circle">01</div>
            <div class="step-title">Get a Quote</div>
            <p class="step-desc">Fill in your shipment details and receive a competitive, all-inclusive quote within hours.</p>
        </div>
        <div class="process-step">
            <div class="step-circle">02</div>
            <div class="step-title">Book & Confirm</div>
            <p class="step-desc">Confirm your booking. We assign a dedicated manager and begin planning your shipment route.</p>
        </div>
        <div class="process-step">
            <div class="step-circle">03</div>
            <div class="step-title">Pickup & Pack</div>
            <p class="step-desc">We collect cargo from your location, inspect, document, and prepare it for transit.</p>
        </div>
        <div class="process-step">
            <div class="step-circle">04</div>
            <div class="step-title">In Transit</div>
            <p class="step-desc">Track your shipment in real-time. Our team monitors progress and handles any issues proactively.</p>
        </div>
        <div class="process-step">
            <div class="step-circle">05</div>
            <div class="step-title">Cleared & Delivered</div>
            <p class="step-desc">Customs cleared, last-mile delivered. You receive a delivery confirmation and full documentation.</p>
        </div>
    </div>
</section>
"""

def get_contact_info():
    return """
<div class="contact-info">
    <div class="contact-item">
        <div class="contact-icon">📍</div>
        <div>
            <div class="contact-label">Address</div>
            <div class="contact-value">A to Z Forward Logistics<br>New Delhi, India — 110001</div>
        </div>
    </div>
    <div class="contact-item">
        <div class="contact-icon">📞</div>
        <div>
            <div class="contact-label">Phone</div>
            <div class="contact-value">+91 98765 43210</div>
        </div>
    </div>
    <div class="contact-item">
        <div class="contact-icon">✉️</div>
        <div>
            <div class="contact-label">Email</div>
            <div class="contact-value">info@atozforward.com</div>
        </div>
    </div>
    <div class="contact-item">
        <div class="contact-icon">🕐</div>
        <div>
            <div class="contact-label">Business Hours</div>
            <div class="contact-value">Mon–Sat: 9:00 AM – 7:00 PM<br>24/7 Emergency Line Available</div>
        </div>
    </div>
</div>
"""

def get_footer():
    return """
<footer class="footer">
    <div>
        <div class="footer-logo">A<span>TO</span>Z <span>FORWARD</span></div>
        <div class="footer-copy" style="margin-top:0.4rem">Your global logistics partner — A to Z.</div>
    </div>
    <div class="footer-links">
        <a class="footer-link" href="#services">Services</a>
        <a class="footer-link" href="#why-us">Why Us</a>
        <a class="footer-link" href="#process">Process</a>
        <a class="footer-link" href="#quote">Get Quote</a>
        <a class="footer-link" href="#contact">Contact</a>
    </div>
    <div class="footer-copy">© 2025 A to Z Forward. All rights reserved.</div>
</footer>
"""
