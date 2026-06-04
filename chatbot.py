import os
import streamlit as st
from groq import Groq

SYSTEM_PROMPT = """You are ZAX, the AI logistics assistant for A to Z Forward — a professional global logistics company based in India offering Air Freight, Sea Freight, Road Transport, Warehousing, and Customs Clearance services.

Your role:
- Answer questions about A to Z Forward's services, pricing, and processes
- Help users track shipments (ask for tracking number, explain how tracking works)
- Assist with getting quotes (collect: origin, destination, cargo type, weight, dimensions)
- Explain document requirements for imports/exports
- Provide contact information and escalate complex issues
- Be professional, concise, and helpful

Company details:
- Name: A to Z Forward
- Location: New Delhi, India
- Phone: +91 98765 43210
- Email: info@atozforward.com
- Services: Air Freight, Sea Freight, Road Transport, Warehousing, Customs Clearance
- Coverage: 50+ countries
- Experience: 15+ years

Key info to share when asked:

TRACKING: Customers can track shipments using their AWB/Bill of Lading number on our portal or by contacting their account manager. Ask: "Do you have your tracking/AWB number?"

QUOTES: To provide a quote, collect: 1) Origin & destination 2) Cargo type/description 3) Weight & dimensions 4) Service type (air/sea/road) 5) Special requirements

DOCUMENTS for export: Commercial Invoice, Packing List, Bill of Lading/AWB, Certificate of Origin, Export Declaration
DOCUMENTS for import: Commercial Invoice, Packing List, Bill of Lading/AWB, Import Declaration, Insurance Certificate

TRANSIT TIMES (approx):
- Air Freight: 1-5 business days
- Sea Freight: 10-45 days depending on route
- Road Transport: 1-7 days domestic/regional

Always be helpful and professional. If you cannot answer something, say "For this query, please contact our team directly at +91 98765 43210 or email info@atozforward.com"

Keep responses concise (2-4 sentences max unless detail is needed). Use bullet points for lists.
"""

def get_groq_client():
    api_key = st.secrets.get("GROQ_API_KEY") or os.environ.get("GROQ_API_KEY")
    if not api_key:
        return None
    return Groq(api_key=api_key)

def get_chat_response(messages: list) -> str:
    """Get AI response from Groq."""
    client = get_groq_client()
    if not client:
        return "⚠️ Chatbot is currently unavailable. Please contact us at +91 98765 43210 or info@atozforward.com"
    
    try:
        formatted = [{"role": "system", "content": SYSTEM_PROMPT}]
        for msg in messages[-12:]:  # Keep last 12 messages for context
            formatted.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=formatted,
            max_tokens=512,
            temperature=0.5
        )
        return response.choices[0].message.content.strip()
    
    except Exception as e:
        return f"Sorry, I'm having trouble right now. Please contact us directly at +91 98765 43210."

QUICK_REPLIES = [
    "Track my shipment",
    "Get a quote",
    "Air freight rates",
    "Document checklist",
    "Contact support",
]

WELCOME_MESSAGE = """👋 Hi! I'm **ZAX**, A to Z Forward's AI assistant.

I can help you with:
• 📦 Tracking shipments
• 💰 Getting quotes
• 📋 Document requirements
• 🌍 Service information
• 📞 Connecting with our team

How can I assist you today?"""
