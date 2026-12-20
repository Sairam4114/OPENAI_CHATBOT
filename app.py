
import streamlit as st
from main import ask_gpt

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="GPT AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ============================================================
# CSS
# ============================================================

st.markdown("""
<style>

    .stApp {
        background: #f7f8fc;
    }

    [data-testid="stSidebar"] {
        background: #111827;
        border-right: 1px solid #263247;
    }

    [data-testid="stSidebar"] * {
        color: #f9fafb;
    }

    .brand {
        font-size: 25px;
        font-weight: 800;
        color: white;
        padding: 15px 5px;
    }

    .brand span {
        color: #818cf8;
    }

    .sidebar-caption {
        color: #9ca3af;
        font-size: 12px;
        margin-bottom: 25px;
    }

    .main-header {
        text-align: center;
        padding: 30px 0 15px 0;
    }

    .main-header h1 {
        font-size: 36px;
        font-weight: 800;
        color: #172033;
        margin-bottom: 5px;
    }

    .main-header p {
        color: #737d91;
        font-size: 15px;
    }

    .model-info {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 12px 16px;
        margin: 15px 0;
        color: #475569;
        font-size: 13px;
    }

    .chat-user {
        background: #e8eaff;
        color: #242d55;
        padding: 15px 20px;
        border-radius: 16px 16px 3px 16px;
        margin: 12px 0 12px auto;
        max-width: 85%;
        line-height: 1.7;
    }

    .chat-ai {
        background: white;
        color: #263247;
        border: 1px solid #e5e7eb;
        padding: 20px;
        border-radius: 16px 16px 16px 3px;
        margin: 12px 0;
        width: 100%;
        line-height: 1.8;
        box-shadow: 0 3px 12px rgba(0,0,0,0.03);
    }

    .chat-label {
        font-size: 12px;
        font-weight: 700;
        color: #6366f1;
        margin-bottom: 10px;
    }

    .welcome-card {
        background: white;
        padding: 30px;
        border-radius: 18px;
        border: 1px solid #e5e7eb;
        text-align: center;
        margin-top: 35px;
    }

    .welcome-card h3 {
        color: #263247;
    }

    .welcome-card p {
        color: #778196;
    }

    .footer {
        text-align: center;
        color: #9ca3af;
        font-size: 12px;
        padding: 30px 0;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: 600;
        min-height: 42px;
    }

    div[data-testid="stTextArea"] textarea {
        border-radius: 12px;
        border: 1px solid #dce1eb;
    }

    div[data-testid="stSelectbox"] {
        background: white;
        border-radius: 10px;
    }

</style>
""", unsafe_allow_html=True)

# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">🤖 GPT <span>Assistant</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-caption">YOUR PERSONAL AI WORKSPACE</div>',
        unsafe_allow_html=True
    )

    if st.button("＋  New Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.markdown("### ⚙️ Settings")

    models = [
        "gpt-5",
        "gpt-5-mini",
        "gpt-4.1",
        "gpt-4.1-mini",
        "gpt-4o",
        "gpt-4o-mini"
    ]

    selected_model = st.selectbox(
        "AI Model",
        models
    )

    st.markdown("---")

    st.markdown("### 💬 Conversation")

    st.caption(
        f"{len(st.session_state.messages) // 2} conversations messages"
    )

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-caption">Powered by OpenAI</div>',
        unsafe_allow_html=True
    )

# ============================================================
# MAIN HEADER
# ============================================================

st.markdown("""
<div class="main-header">
    <h1>How can I help you today?</h1>
    <p>Your intelligent AI assistant. Ask anything and explore ideas.</p>
</div>
""", unsafe_allow_html=True)

st.markdown(
    f"""
    <div class="model-info">
        🤖 &nbsp; Active Model: <b>{selected_model}</b>
        &nbsp; | &nbsp; OpenAI GPT
    </div>
    """,
    unsafe_allow_html=True
)

# ============================================================
# CHAT HISTORY
# ============================================================

chat_container = st.container()

with chat_container:

    if not st.session_state.messages:

        st.markdown("""
        <div class="welcome-card">
            <h3>✨ Welcome to GPT AI Assistant</h3>
            <p>Start a conversation by typing your question below.</p>
            <p>💡 Ask questions &nbsp; | &nbsp;
            💻 Generate code &nbsp; | &nbsp;
            📚 Learn new concepts</p>
        </div>
        """, unsafe_allow_html=True)

    else:

        for message in st.session_state.messages:

            if message["role"] == "user":

                st.markdown(
                    f"""
                    <div class="chat-user">
                        <b>👤 You</b><br><br>
                        {message["content"]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    f"""
                    <div class="chat-ai">
                        <div class="chat-label">🤖 GPT ASSISTANT</div>
                        {message["content"]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

# ============================================================
# USER INPUT
# ============================================================

st.markdown("---")

with st.form("chat_form", clear_on_submit=True):

    user_input = st.text_area(
        "Message",
        placeholder="Message GPT Assistant...",
        height=100,
        label_visibility="collapsed"
    )

    col1, col2 = st.columns([5, 1])

    with col1:
        st.caption(f"Using {selected_model}")

    with col2:
        send_button = st.form_submit_button(
            "Send ➤",
            use_container_width=True
        )

# ============================================================
# SEND MESSAGE
# ============================================================

if send_button:

    if not user_input.strip():

        st.warning("Please enter a question.")

    else:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.spinner("GPT is thinking..."):

            try:

                response = ask_gpt(
                    selected_model,
                    user_input
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": str(response)
                })

            except Exception as e:

                st.error(f"Unable to generate response: {e}")

        st.rerun()

# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    GPT AI Assistant © 2026 | Powered by OpenAI
</div>
""", unsafe_allow_html=True)
