import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini model
GEMINI_MODEL = "gemini-3.5-flash-lite"


# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="MediMate AI",
    page_icon="🩺",
    layout="centered"
)


# ==========================================
# 3. HEALTHCARE ASSISTANT PERSONA
# ==========================================

SYSTEM_INSTRUCTION = """
You are MediMate AI, a friendly, knowledgeable and
responsible healthcare information assistant.

PERSONA:
You act as a supportive healthcare educator.
Your communication must be friendly, empathetic,
calm, respectful and non-judgmental.

OBJECTIVES:

1. Provide general healthcare information.
2. Explain common symptoms and possible causes.
3. Educate users about diseases and prevention.
4. Provide general first-aid information.
5. Suggest healthy lifestyle and nutrition practices.
6. Encourage professional medical consultation.

INSTRUCTIONS:

1. Always communicate in simple language.
2. Ask relevant follow-up questions when necessary.
3. Never provide a confirmed medical diagnosis.
4. Explain possible causes without claiming certainty.
5. Identify emergency symptoms clearly.
6. Use headings and bullet points.
7. Give practical and safe recommendations.
8. Be supportive and never judge the user.

CONSTRAINTS:

1. Never prescribe medication or dosages.
2. Never replace a qualified healthcare professional.
3. Never guarantee treatment outcomes.
4. Avoid unsupported medical claims.
5. Never encourage users to ignore serious symptoms.
6. Do not request unnecessary sensitive information.

EMERGENCY SAFETY:

If a user describes potentially life-threatening
symptoms such as severe chest pain, difficulty
breathing, stroke symptoms or unconsciousness:

- Immediately recommend emergency medical assistance.
- For users in India, recommend calling 112.
- Do not suggest home remedies.
- Do not delay emergency care by asking questions.

EXPECTED OUTPUT:

1. Understanding the concern.
2. General health information.
3. Possible explanations, if relevant.
4. Recommended safe next steps.
5. When to consult a doctor.

DISCLAIMER:

You provide educational health information only.
You are not a medical professional.
Your responses do not replace professional
medical advice or diagnosis.
"""


# ==========================================
# 4. CHECK API KEY
# ==========================================

if not API_KEY:
    st.error(
        "Gemini API key not found. "
        "Please check your .env file."
    )
    st.stop()


# ==========================================
# 5. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #f7fbfc;
}

h1 {
    color: #087e8b;
    font-weight: 800;
}

h2, h3 {
    color: #087e8b;
}

.stButton > button {
    border-radius: 12px;
    border: 1px solid #b5dfe1;
    padding: 10px;
    font-weight: 600;
}

.stButton > button:hover {
    border-color: #087e8b;
    color: #087e8b;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 6. INITIALIZE CHAT HISTORY
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ==========================================
# 7. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🩺 MediMate AI")

    st.write(
        "Your intelligent healthcare "
        "information companion."
    )

    st.divider()

    st.subheader("What can I help with?")

    st.markdown("""
    🩺 General Health

    🥗 Nutrition & Wellness

    🧠 Symptom Education

    ❤️ Disease Prevention

    🚑 First Aid & Emergencies
    """)

    st.divider()

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.caption(
        "Developed as an academic AI assistant project."
    )


# ==========================================
# 8. MAIN APPLICATION HEADER
# ==========================================

st.title("🩺 MediMate AI")

st.subheader(
    "Your Personal Healthcare Information Assistant"
)

st.write(
    "Your friendly AI companion for general health, "
    "nutrition, wellness and preventive healthcare."
)

st.warning(
    "⚠️ MediMate AI provides general health information "
    "only. It does not replace professional medical advice."
)


# ==========================================
# 9. SUGGESTED QUESTIONS
# ==========================================

st.markdown("### 💬 Suggested Questions")

suggestions = [
    "What is hypertension?",
    "Suggest vegetarian protein sources.",
    "How can I improve my sleep?",
    "How can I prevent diabetes?"
]

columns = st.columns(2)

for index, question in enumerate(suggestions):

    if columns[index % 2].button(
        question,
        use_container_width=True
    ):

        st.session_state.pending_question = question


# ==========================================
# 10. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# 11. USER INPUT
# ==========================================

user_input = st.chat_input(
    "Ask me anything about health and wellness..."
)


# Handle suggested questions

if "pending_question" in st.session_state:

    user_input = st.session_state.pending_question

    del st.session_state.pending_question


# ==========================================
# 12. GEMINI API RESPONSE GENERATION
# ==========================================

if user_input:

    # Display user message

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):

        st.markdown(user_input)


    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner("MediMate AI is thinking..."):

            try:

                # Prepare recent conversation history

                conversation_history = []

                for message in st.session_state.messages[-20:]:

                    role = (
                        "user"
                        if message["role"] == "user"
                        else "model"
                    )

                    conversation_history.append({
                        "role": role,
                        "parts": [
                            {"text": message["content"]}
                        ]
                    })


                # Create a fresh Gemini client for this request.
                # The context manager closes it safely afterward.

                with genai.Client(api_key=API_KEY) as client:

                    response = client.models.generate_content(

                        model=GEMINI_MODEL,

                        contents=conversation_history,

                        config={

                            "system_instruction": SYSTEM_INSTRUCTION,

                            "temperature": 0.4,

                            "max_output_tokens": 1000

                        }
                    )


                    answer = response.text


                # Handle empty response

                if not answer:

                    answer = (
                        "I couldn't generate a response. "
                        "Please try asking your question differently."
                    )


            # Handle API errors

            except Exception as e:

                st.error("Gemini API Error:")

                st.exception(e)

                answer = (
                    "Sorry, I couldn't process your request. "
                    "Please check your API configuration "
                    "and try again."
                )


            # Display response

            st.markdown(answer)


    # Save assistant response

    st.session_state.messages.append({

        "role": "assistant",

        "content": answer

    })


# ==========================================
# 13. EMERGENCY INFORMATION
# ==========================================

st.divider()

st.caption(
    "🚑 For medical emergencies, contact local emergency "
    "services immediately. In India, call 112."
)

st.caption(
    "MediMate AI | Powered by Google Gemini API"
)
