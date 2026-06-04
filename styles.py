def get_styles():
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;600;700;800;900&family=Barlow:wght@300;400;500;600&display=swap');

/* ── Reset & Base ─────────────────────────────────────── */
html, body, [data-testid="stApp"] {
    background-color: #060810 !important;
    color: #e8eaf0 !important;
    font-family: 'Barlow', sans-serif !important;
    scroll-behavior: smooth;
}
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stAppViewContainer"] { background: #060810; }
.main .block-container { padding: 0 !important; max-width: 100% !important; }
section[data-testid="stSidebar"] { display: none; }

/* ── CSS Variables ────────────────────────────────────── */
:root {
    --orange: #F97316;
    --orange-dim: #c45a0e;
    --dark: #060810;
    --dark2: #0d1117;
    --dark3: #111520;
    --dark4: #161b28;
    --border: #1e2535;
    --text: #e8eaf0;
    --muted: #6b7280;
    --subtle: #374151;
}

/* ── Navbar ───────────────────────────────────────────── */
.navbar {
    position: sticky; top: 0; z-index: 999;
    background: rgba(6,8,16,0.95);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border);
    padding: 0 4rem;
    display: flex; align-items: center; justify-content: space-between;
    height: 70px;
}
.nav-logo {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1.6rem; font-weight: 900;
    color: var(--text); letter-spacing: 1px;
}
.nav-logo span { color: var(--orange); }
.nav-links { display: flex; gap: 2.5rem; align-items: center; }
.nav-link {
    font-size: 0.85rem; font-weight: 600;
    color: var(--muted); text-decoration: none;
    text-transform: uppercase; letter-spacing: 1.5px;
    transition: color 0.2s;
    cursor: pointer;
}
.nav-link:hover { color: var(--orange); }
.nav-cta {
    background: var(--orange);
    color: #fff !important;
    padding: 0.5rem 1.4rem;
    border-radius: 4px;
    font-weight: 700;
}
.nav-cta:hover { background: var(--orange-dim) !important; color: #fff !important; }

/* ── Hero ─────────────────────────────────────────────── */
.hero {
    min-height: 92vh;
    background: var(--dark);
    position: relative;
    overflow: hidden;
    display: flex; align-items: center;
    padding: 0 4rem;
}
.hero-grid-bg {
    position: absolute; inset: 0;
    background-image:
        linear-gradient(rgba(249,115,22,0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(249,115,22,0.04) 1px, transparent 1px);
    background-size: 60px 60px;
    mask-image: radial-gradient(ellipse 80% 60% at 50% 50%, black 40%, transparent 100%);
}
.hero-glow {
    position: absolute;
    width: 700px; height: 700px;
    background: radial-gradient(circle, rgba(249,115,22,0.12) 0%, transparent 70%);
    top: -100px; right: -100px;
    pointer-events: none;
}
.hero-glow2 {
    position: absolute;
    width: 400px; height: 400px;
    background: radial-gradient(circle, rgba(59,130,246,0.07) 0%, transparent 70%);
    bottom: 0; left: 20%;
    pointer-events: none;
}
.hero-content { position: relative; z-index: 2; max-width: 760px; }
.hero-badge {
    display: inline-flex; align-items: center; gap: 0.5rem;
    background: rgba(249,115,22,0.1);
    border: 1px solid rgba(249,115,22,0.3);
    border-radius: 100px;
    padding: 0.35rem 1rem;
    font-size: 0.75rem; font-weight: 600;
    color: var(--orange); text-transform: uppercase; letter-spacing: 1.5px;
    margin-bottom: 1.5rem;
}
.hero-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: clamp(3.5rem, 7vw, 6.5rem);
    font-weight: 900; line-height: 0.95;
    color: var(--text); margin-bottom: 1.5rem;
    text-transform: uppercase; letter-spacing: -1px;
}
.hero-title .accent { color: var(--orange); }
.hero-title .stroke {
    -webkit-text-stroke: 2px var(--orange);
    color: transparent;
}
.hero-sub {
    font-size: 1.1rem; color: var(--muted);
    line-height: 1.7; max-width: 560px;
    margin-bottom: 2.5rem; font-weight: 400;
}
.hero-btns { display: flex; gap: 1rem; flex-wrap: wrap; }
.btn-primary {
    background: var(--orange);
    color: #fff; border: none;
    padding: 0.9rem 2.2rem;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1rem; font-weight: 700;
    letter-spacing: 1px; text-transform: uppercase;
    border-radius: 4px; cursor: pointer;
    transition: all 0.2s; text-decoration: none;
    display: inline-block;
}
.btn-primary:hover { background: var(--orange-dim); transform: translateY(-2px); }
.btn-outline {
    background: transparent;
    color: var(--text);
    border: 1px solid var(--border);
    padding: 0.9rem 2.2rem;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1rem; font-weight: 700;
    letter-spacing: 1px; text-transform: uppercase;
    border-radius: 4px; cursor: pointer;
    transition: all 0.2s; text-decoration: none;
    display: inline-block;
}
.btn-outline:hover { border-color: var(--orange); color: var(--orange); }

/* ── Stats Bar ────────────────────────────────────────── */
.stats-bar {
    background: var(--dark3);
    border-top: 1px solid var(--border);
    border-bottom: 1px solid var(--border);
    padding: 2rem 4rem;
    display: flex; justify-content: space-around; align-items: center;
    flex-wrap: wrap; gap: 2rem;
}
.stat-item { text-align: center; }
.stat-num {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 2.8rem; font-weight: 900;
    color: var(--orange); line-height: 1;
}
.stat-label {
    font-size: 0.75rem; color: var(--muted);
    text-transform: uppercase; letter-spacing: 1.5px;
    margin-top: 0.3rem;
}

/* ── Section commons ──────────────────────────────────── */
.section { padding: 6rem 4rem; }
.section-alt { background: var(--dark2); }
.section-tag {
    font-size: 0.72rem; font-weight: 700;
    color: var(--orange); text-transform: uppercase;
    letter-spacing: 3px; margin-bottom: 0.8rem;
}
.section-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: clamp(2rem, 4vw, 3.2rem);
    font-weight: 800; text-transform: uppercase;
    line-height: 1.05; margin-bottom: 1rem;
    color: var(--text);
}
.section-title .accent { color: var(--orange); }
.section-sub { font-size: 1rem; color: var(--muted); max-width: 560px; line-height: 1.7; }

/* ── Services Grid ────────────────────────────────────── */
.services-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 1.5px;
    background: var(--border);
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
    margin-top: 3rem;
}
.service-card {
    background: var(--dark3);
    padding: 2.5rem;
    transition: background 0.3s;
    position: relative;
    overflow: hidden;
}
.service-card::before {
    content: '';
    position: absolute; top: 0; left: 0;
    width: 3px; height: 0;
    background: var(--orange);
    transition: height 0.3s;
}
.service-card:hover { background: var(--dark4); }
.service-card:hover::before { height: 100%; }
.service-icon {
    font-size: 2.5rem; margin-bottom: 1.2rem;
    display: block;
}
.service-name {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1.3rem; font-weight: 800;
    text-transform: uppercase; letter-spacing: 0.5px;
    color: var(--text); margin-bottom: 0.7rem;
}
.service-desc { font-size: 0.9rem; color: var(--muted); line-height: 1.7; }
.service-tags { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-top: 1.2rem; }
.service-tag {
    font-size: 0.7rem; font-weight: 600;
    color: var(--orange); background: rgba(249,115,22,0.08);
    border: 1px solid rgba(249,115,22,0.2);
    padding: 0.2rem 0.6rem; border-radius: 3px;
    text-transform: uppercase; letter-spacing: 0.5px;
}

/* ── Why Choose Us ────────────────────────────────────── */
.why-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 2rem; margin-top: 3rem;
}
.why-card {
    padding: 2rem;
    border: 1px solid var(--border);
    border-radius: 10px;
    background: var(--dark3);
    transition: border-color 0.3s, transform 0.2s;
}
.why-card:hover { border-color: var(--orange); transform: translateY(-4px); }
.why-num {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 3rem; font-weight: 900;
    color: rgba(249,115,22,0.15); line-height: 1;
    margin-bottom: 0.5rem;
}
.why-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1.1rem; font-weight: 800;
    text-transform: uppercase; color: var(--text);
    margin-bottom: 0.5rem;
}
.why-desc { font-size: 0.87rem; color: var(--muted); line-height: 1.6; }

/* ── Process Section ──────────────────────────────────── */
.process-steps {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 0; margin-top: 3rem;
    position: relative;
}
.process-step {
    padding: 2rem;
    text-align: center;
    position: relative;
}
.process-step::after {
    content: '→';
    position: absolute; right: -0.5rem; top: 2.2rem;
    font-size: 1.5rem; color: var(--border);
}
.process-step:last-child::after { display: none; }
.step-circle {
    width: 60px; height: 60px;
    background: var(--dark4);
    border: 2px solid var(--border);
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1.4rem; font-weight: 900;
    color: var(--orange);
    margin: 0 auto 1rem;
    transition: border-color 0.3s;
}
.process-step:hover .step-circle { border-color: var(--orange); }
.step-title {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1rem; font-weight: 800;
    text-transform: uppercase; color: var(--text);
    margin-bottom: 0.4rem;
}
.step-desc { font-size: 0.83rem; color: var(--muted); line-height: 1.5; }

/* ── Quote Form ───────────────────────────────────────── */
.quote-section {
    background: var(--dark2);
    padding: 6rem 4rem;
}
.quote-inner {
    max-width: 800px; margin: 0 auto;
    background: var(--dark3);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 3rem;
}
.form-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.5rem;
    margin-top: 2rem;
}
.form-group { display: flex; flex-direction: column; gap: 0.5rem; }
.form-group.full { grid-column: 1 / -1; }
.form-label {
    font-size: 0.75rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 1px;
    color: var(--muted);
}
.form-input, .form-select, .form-textarea {
    background: var(--dark4) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--text) !important;
    font-family: 'Barlow', sans-serif !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s;
    width: 100%;
    outline: none;
}
.form-input:focus, .form-select:focus, .form-textarea:focus {
    border-color: var(--orange) !important;
}
.form-select option { background: var(--dark4); }
.form-textarea { min-height: 100px; resize: vertical; }

/* ── Contact Section ──────────────────────────────────── */
.contact-grid {
    display: grid;
    grid-template-columns: 1fr 2fr;
    gap: 4rem;
    margin-top: 3rem;
}
.contact-info { display: flex; flex-direction: column; gap: 2rem; }
.contact-item { display: flex; gap: 1rem; align-items: flex-start; }
.contact-icon {
    width: 44px; height: 44px; min-width: 44px;
    background: rgba(249,115,22,0.1);
    border: 1px solid rgba(249,115,22,0.2);
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.1rem;
}
.contact-label {
    font-size: 0.7rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 1.5px;
    color: var(--muted); margin-bottom: 0.2rem;
}
.contact-value { font-size: 0.95rem; color: var(--text); }

/* ── Footer ───────────────────────────────────────────── */
.footer {
    background: var(--dark);
    border-top: 1px solid var(--border);
    padding: 3rem 4rem;
    display: flex; justify-content: space-between; align-items: center;
    flex-wrap: wrap; gap: 1.5rem;
}
.footer-logo {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1.4rem; font-weight: 900; color: var(--text);
}
.footer-logo span { color: var(--orange); }
.footer-copy { font-size: 0.83rem; color: var(--muted); }
.footer-links { display: flex; gap: 1.5rem; }
.footer-link { font-size: 0.83rem; color: var(--muted); text-decoration: none; }
.footer-link:hover { color: var(--orange); }

/* ── Chatbot ──────────────────────────────────────────── */
.chat-fab {
    position: fixed; bottom: 2rem; right: 2rem; z-index: 1000;
    width: 60px; height: 60px;
    background: var(--orange);
    border-radius: 50%; border: none;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.5rem; cursor: pointer;
    box-shadow: 0 8px 32px rgba(249,115,22,0.4);
    transition: transform 0.2s, box-shadow 0.2s;
}
.chat-fab:hover { transform: scale(1.1); box-shadow: 0 12px 40px rgba(249,115,22,0.5); }

.chat-window {
    position: fixed; bottom: 5.5rem; right: 2rem; z-index: 1000;
    width: 380px;
    background: var(--dark3);
    border: 1px solid var(--border);
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 20px 60px rgba(0,0,0,0.6);
    display: flex; flex-direction: column;
    height: 520px;
}
.chat-header {
    background: var(--dark4);
    border-bottom: 1px solid var(--border);
    padding: 1rem 1.2rem;
    display: flex; align-items: center; gap: 0.8rem;
}
.chat-avatar {
    width: 36px; height: 36px;
    background: var(--orange);
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 1rem;
}
.chat-agent-name {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 1rem; font-weight: 800;
    text-transform: uppercase; color: var(--text);
}
.chat-status {
    font-size: 0.72rem; color: #22c55e;
    display: flex; align-items: center; gap: 0.3rem;
}
.chat-status::before {
    content: ''; width: 6px; height: 6px;
    background: #22c55e; border-radius: 50%;
    display: inline-block;
}
.chat-messages {
    flex: 1; overflow-y: auto;
    padding: 1rem; display: flex; flex-direction: column; gap: 0.8rem;
}
.chat-messages::-webkit-scrollbar { width: 4px; }
.chat-messages::-webkit-scrollbar-track { background: transparent; }
.chat-messages::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }

.msg-bot, .msg-user {
    max-width: 85%; padding: 0.75rem 1rem;
    border-radius: 12px; font-size: 0.88rem; line-height: 1.55;
}
.msg-bot {
    background: var(--dark4);
    border: 1px solid var(--border);
    color: var(--text);
    align-self: flex-start;
    border-bottom-left-radius: 4px;
}
.msg-user {
    background: var(--orange);
    color: #fff;
    align-self: flex-end;
    border-bottom-right-radius: 4px;
}
.msg-time {
    font-size: 0.68rem; color: var(--muted);
    margin-top: 0.2rem;
}
.msg-bot .msg-time { text-align: left; }
.msg-user .msg-time { text-align: right; }

.chat-quick-replies {
    padding: 0 1rem 0.5rem;
    display: flex; flex-wrap: wrap; gap: 0.4rem;
}
.quick-reply {
    font-size: 0.75rem; font-weight: 600;
    color: var(--orange);
    background: rgba(249,115,22,0.08);
    border: 1px solid rgba(249,115,22,0.25);
    border-radius: 100px;
    padding: 0.3rem 0.8rem;
    cursor: pointer;
    transition: background 0.2s;
    white-space: nowrap;
}
.quick-reply:hover { background: rgba(249,115,22,0.2); }

.chat-input-row {
    border-top: 1px solid var(--border);
    padding: 0.8rem;
    display: flex; gap: 0.6rem; align-items: flex-end;
}
.chat-input {
    flex: 1;
    background: var(--dark4) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'Barlow', sans-serif !important;
    font-size: 0.88rem !important;
    padding: 0.6rem 0.9rem !important;
    resize: none; outline: none;
    transition: border-color 0.2s;
    min-height: 38px; max-height: 100px;
}
.chat-input:focus { border-color: var(--orange) !important; }
.chat-send {
    width: 38px; height: 38px; min-width: 38px;
    background: var(--orange); border: none;
    border-radius: 8px; cursor: pointer;
    display: flex; align-items: center; justify-content: center;
    font-size: 1rem; transition: background 0.2s;
    color: white;
}
.chat-send:hover { background: var(--orange-dim); }

/* ── Streamlit widget overrides ───────────────────────── */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stSelectbox"] select {
    background: #111520 !important;
    border: 1px solid #1e2535 !important;
    border-radius: 6px !important;
    color: #e8eaf0 !important;
    font-family: 'Barlow', sans-serif !important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {
    border-color: #F97316 !important;
    box-shadow: 0 0 0 2px rgba(249,115,22,0.15) !important;
}
[data-testid="baseButton-primary"] {
    background: #F97316 !important;
    border: none !important;
    border-radius: 4px !important;
    font-family: 'Barlow Condensed', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
    font-size: 1rem !important;
}
[data-testid="baseButton-primary"]:hover {
    background: #c45a0e !important;
}
[data-testid="baseButton-secondary"] {
    background: transparent !important;
    border: 1px solid #1e2535 !important;
    color: #6b7280 !important;
    border-radius: 4px !important;
}
[data-testid="baseButton-secondary"]:hover {
    border-color: #F97316 !important;
    color: #F97316 !important;
}
.stSuccess { background: rgba(34,197,94,0.1) !important; border: 1px solid rgba(34,197,94,0.3) !important; border-radius: 8px !important; }
.stWarning { background: rgba(249,115,22,0.1) !important; border: 1px solid rgba(249,115,22,0.3) !important; border-radius: 8px !important; }

/* ── Animations ───────────────────────────────────────── */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(24px); }
    to   { opacity: 1; transform: translateY(0); }
}
.fade-up { animation: fadeUp 0.6s ease forwards; }
.fade-up-1 { animation-delay: 0.1s; opacity: 0; }
.fade-up-2 { animation-delay: 0.2s; opacity: 0; }
.fade-up-3 { animation-delay: 0.35s; opacity: 0; }
.fade-up-4 { animation-delay: 0.5s; opacity: 0; }

@keyframes pulse-glow {
    0%, 100% { box-shadow: 0 8px 32px rgba(249,115,22,0.3); }
    50%       { box-shadow: 0 8px 40px rgba(249,115,22,0.6); }
}
.pulse { animation: pulse-glow 2.5s infinite; }

/* ── Responsive ───────────────────────────────────────── */
@media (max-width: 768px) {
    .navbar { padding: 0 1.5rem; }
    .nav-links { display: none; }
    .hero { padding: 4rem 1.5rem; min-height: 80vh; }
    .section { padding: 4rem 1.5rem; }
    .stats-bar { padding: 2rem 1.5rem; }
    .contact-grid { grid-template-columns: 1fr; }
    .form-grid { grid-template-columns: 1fr; }
    .chat-window { width: calc(100vw - 2rem); right: 1rem; }
    .footer { padding: 2rem 1.5rem; flex-direction: column; text-align: center; }
}
</style>
"""
