import streamlit as st
import datetime
from components.styles import get_styles
from components.sections import (
    get_navbar, get_hero, get_stats, get_services,
    get_why_us, get_process, get_contact_info, get_footer
)
from components.chatbot import get_chat_response, QUICK_REPLIES, WELCOME_MESSAGE

# ── Page Config ────────────────────────────────────────────────────
st.set_page_config(
    page_title="A to Z Forward | Global Logistics",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Session State ──────────────────────────────────────────────────
if "chat_open" not in st.session_state:
    st.session_state.chat_open = False
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": WELCOME_MESSAGE}
    ]
if "quote_submitted" not in st.session_state:
    st.session_state.quote_submitted = False
if "contact_submitted" not in st.session_state:
    st.session_state.contact_submitted = False

# ── Styles ─────────────────────────────────────────────────────────
st.markdown(get_styles(), unsafe_allow_html=True)

# ── Navbar ─────────────────────────────────────────────────────────
st.markdown(get_navbar(), unsafe_allow_html=True)

# ── Hero ───────────────────────────────────────────────────────────
st.markdown(get_hero(), unsafe_allow_html=True)

# ── Stats Bar ──────────────────────────────────────────────────────
st.markdown(get_stats(), unsafe_allow_html=True)

# ── Services ───────────────────────────────────────────────────────
st.markdown(get_services(), unsafe_allow_html=True)

# ── Why Us ─────────────────────────────────────────────────────────
st.markdown(get_why_us(), unsafe_allow_html=True)

# ── Process ────────────────────────────────────────────────────────
st.markdown(get_process(), unsafe_allow_html=True)

# ── Quote Form ─────────────────────────────────────────────────────
st.markdown("""
<div class="quote-section" id="quote">
    <div style="text-align:center; margin-bottom:0.5rem">
        <div class="section-tag" style="justify-content:center; display:flex">Get Started</div>
        <h2 class="section-title">Request a <span class="accent">Free Quote</span></h2>
        <p class="section-sub" style="margin:0 auto">Tell us about your shipment and we'll get back to you with a competitive quote within 2 hours.</p>
    </div>
</div>
""", unsafe_allow_html=True)

with st.container():
    st.markdown('<div style="max-width:800px; margin:0 auto; padding: 0 4rem 4rem;">', unsafe_allow_html=True)

    if st.session_state.quote_submitted:
        st.success("✅ Quote request submitted! Our team will contact you within 2 hours.")
        if st.button("Submit Another Request", type="secondary"):
            st.session_state.quote_submitted = False
            st.rerun()
    else:
        with st.form("quote_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                full_name = st.text_input("Full Name *", placeholder="John Smith")
                company = st.text_input("Company Name", placeholder="Your Company Ltd.")
                origin = st.text_input("Origin City/Port *", placeholder="Mumbai, India")
                cargo_type = st.text_input("Cargo Type *", placeholder="Electronics, Machinery, etc.")
                weight = st.text_input("Weight (kg) *", placeholder="500 kg")
            with c2:
                email = st.text_input("Email Address *", placeholder="john@company.com")
                phone = st.text_input("Phone Number *", placeholder="+91 98765 43210")
                destination = st.text_input("Destination City/Port *", placeholder="Dubai, UAE")
                service = st.selectbox("Service Required *", [
                    "Select Service",
                    "Air Freight", "Sea Freight (FCL)",
                    "Sea Freight (LCL)", "Road Transport",
                    "Warehousing", "Customs Clearance", "Full Supply Chain"
                ])
                dimensions = st.text_input("Dimensions (L×W×H cm)", placeholder="100×80×60 cm")

            special_req = st.text_area("Special Requirements / Notes", placeholder="Hazardous material, temperature controlled, fragile, etc.", height=100)

            submitted = st.form_submit_button("Submit Quote Request →", type="primary", use_container_width=True)

            if submitted:
                if full_name and email and origin and destination and cargo_type and weight and service != "Select Service":
                    st.session_state.quote_submitted = True
                    st.rerun()
                else:
                    st.warning("Please fill in all required fields (marked with *).")

    st.markdown('</div>', unsafe_allow_html=True)

# ── Contact Section ────────────────────────────────────────────────
st.markdown("""
<section class="section" id="contact">
    <div class="section-tag">Get in Touch</div>
    <h2 class="section-title">Contact <span class="accent">Our Team</span></h2>
    <p class="section-sub">Have a question or need a custom solution? Our logistics experts are ready to help.</p>
    <div class="contact-grid">
""", unsafe_allow_html=True)

# Left: contact info
st.markdown(get_contact_info(), unsafe_allow_html=True)

# Right: contact form — close the contact-grid div
st.markdown('</div></section>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div style="padding: 0 4rem 4rem; max-width: 700px; margin-left: auto; margin-right: 2rem;">', unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#0d1117; border:1px solid #1e2535; border-radius:12px; padding:2rem;">
    <h3 style="font-family:\'Barlow Condensed\',sans-serif; font-weight:800; font-size:1.4rem; text-transform:uppercase; margin-bottom:1.5rem; color:#e8eaf0;">Send Us a Message</h3>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.contact_submitted:
        st.success("✅ Message received! We'll get back to you within 24 hours.")
        if st.button("Send Another Message", type="secondary", key="reset_contact"):
            st.session_state.contact_submitted = False
            st.rerun()
    else:
        with st.form("contact_form", clear_on_submit=True):
            cc1, cc2 = st.columns(2)
            with cc1:
                c_name = st.text_input("Your Name *", placeholder="Jane Doe")
            with cc2:
                c_email = st.text_input("Email *", placeholder="jane@company.com")

            c_subject = st.selectbox("Subject", [
                "General Inquiry",
                "Service Question",
                "Quote Request",
                "Shipment Issue",
                "Partnership / Business",
                "Other"
            ])
            c_message = st.text_area("Message *", placeholder="Tell us how we can help you...", height=140)

            c_submit = st.form_submit_button("Send Message →", type="primary", use_container_width=True)

            if c_submit:
                if c_name and c_email and c_message:
                    st.session_state.contact_submitted = True
                    st.rerun()
                else:
                    st.warning("Please fill in your name, email, and message.")

    st.markdown('</div>', unsafe_allow_html=True)

# ── Footer ─────────────────────────────────────────────────────────
st.markdown(get_footer(), unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════
# CHATBOT WIDGET (Fixed Bottom Right)
# ══════════════════════════════════════════════════════════════════

# Toggle chat open/closed
col_fab1, col_fab2 = st.columns([10, 1])
with col_fab2:
    chat_btn_label = "✕" if st.session_state.chat_open else "💬"
    if st.button(chat_btn_label, key="chat_fab", help="Chat with ZAX"):
        st.session_state.chat_open = not st.session_state.chat_open
        st.rerun()

# Style the FAB button properly
st.markdown("""
<style>
div[data-testid="column"]:last-child button[kind="secondary"] {
    position: fixed !important;
    bottom: 2rem !important;
    right: 2rem !important;
    width: 60px !important; height: 60px !important;
    border-radius: 50% !important;
    background: #F97316 !important;
    border: none !important;
    color: white !important;
    font-size: 1.5rem !important;
    z-index: 1001 !important;
    box-shadow: 0 8px 32px rgba(249,115,22,0.45) !important;
    animation: pulse-glow 2.5s infinite;
}
</style>
""", unsafe_allow_html=True)

# Chat Window
if st.session_state.chat_open:
    st.markdown("""
    <div style="
        position: fixed; bottom: 5.5rem; right: 2rem; z-index: 1000;
        width: 380px; background: #111520;
        border: 1px solid #1e2535; border-radius: 16px;
        overflow: hidden; box-shadow: 0 20px 60px rgba(0,0,0,0.7);
        display: flex; flex-direction: column;
    ">
    <!-- Header -->
    <div style="background:#161b28; border-bottom:1px solid #1e2535; padding:1rem 1.2rem; display:flex; align-items:center; gap:0.8rem;">
        <div style="width:36px; height:36px; background:#F97316; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:1rem;">🤖</div>
        <div>
            <div style="font-family:\'Barlow Condensed\',sans-serif; font-weight:800; text-transform:uppercase; font-size:1rem; color:#e8eaf0;">ZAX — AI Assistant</div>
            <div style="font-size:0.72rem; color:#22c55e; display:flex; align-items:center; gap:0.3rem;">● Online</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Messages area
    st.markdown('<div style="padding: 0.8rem 1rem; max-height: 320px; overflow-y: auto;">', unsafe_allow_html=True)

    for msg in st.session_state.messages:
        now = datetime.datetime.now().strftime("%I:%M %p")
        if msg["role"] == "assistant":
            st.markdown(f"""
            <div style="max-width:85%; background:#161b28; border:1px solid #1e2535; border-radius:12px; border-bottom-left-radius:4px; padding:0.75rem 1rem; margin-bottom:0.6rem; font-size:0.87rem; line-height:1.55; color:#e8eaf0;">
                {msg["content"].replace(chr(10), '<br>')}
                <div style="font-size:0.68rem; color:#6b7280; margin-top:0.3rem;">{now}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style="max-width:85%; background:#F97316; border-radius:12px; border-bottom-right-radius:4px; padding:0.75rem 1rem; margin-bottom:0.6rem; margin-left:auto; font-size:0.87rem; line-height:1.55; color:#fff;">
                {msg["content"]}
                <div style="font-size:0.68rem; color:rgba(255,255,255,0.6); margin-top:0.3rem; text-align:right;">{now}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Quick replies
    st.markdown('<div style="padding:0 1rem 0.5rem; display:flex; flex-wrap:wrap; gap:0.4rem;">', unsafe_allow_html=True)
    qr_cols = st.columns(len(QUICK_REPLIES))
    for i, qr in enumerate(QUICK_REPLIES):
        with qr_cols[i]:
            if st.button(qr, key=f"qr_{i}", help=qr):
                st.session_state.messages.append({"role": "user", "content": qr})
                with st.spinner(""):
                    reply = get_chat_response(st.session_state.messages)
                st.session_state.messages.append({"role": "assistant", "content": reply})
                st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # Input row
    st.markdown('<div style="border-top:1px solid #1e2535; padding:0.8rem; display:flex; gap:0.6rem; align-items:flex-end;">', unsafe_allow_html=True)

    inp_col, send_col = st.columns([5, 1])
    with inp_col:
        user_input = st.text_input(
            "message",
            placeholder="Ask ZAX anything...",
            label_visibility="collapsed",
            key="chat_input"
        )
    with send_col:
        send_btn = st.button("➤", key="chat_send", type="primary")

    st.markdown('</div></div>', unsafe_allow_html=True)

    # Handle send
    if (send_btn or user_input) and user_input.strip():
        st.session_state.messages.append({"role": "user", "content": user_input.strip()})
        with st.spinner("ZAX is thinking..."):
            reply = get_chat_response(st.session_state.messages)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    # Clear chat
    if st.button("🗑 Clear Chat", key="clear_chat", type="secondary"):
        st.session_state.messages = [{"role": "assistant", "content": WELCOME_MESSAGE}]
        st.rerun()
