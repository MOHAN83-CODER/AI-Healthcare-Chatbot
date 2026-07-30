import streamlit as st
from aimedic import AI
from streamlit_mic_recorder import speech_to_text

st.set_page_config(
    page_title="Healthcare Assistant",
    page_icon="💊",
    layout="centered"
)

st.title("💊 AI Healthcare Assistant")
st.write("Ask health-related questions using text or voice!")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful healthcare assistant."
        }
    ]

# Load AI
ai = AI()

# -------------------------------
# Text Input
# -------------------------------

user_input = st.text_input(
    "⌨️ Type your healthcare question:",
    placeholder="Example: What are the symptoms of fever?"
)

# -------------------------------
# Voice Input
# -------------------------------

st.write("### 🎤 Or ask using your voice")

voice_input = speech_to_text(
    language="en",
    start_prompt="🎤 Start Speaking",
    stop_prompt="⏹️ Stop Recording",
    just_once=True,
    use_container_width=True,
    key="voice_input"
)

# -------------------------------
# Select User Input
# -------------------------------

if voice_input:
    user_input = voice_input
    st.success(f"🎤 You said: {voice_input}")

# -------------------------------
# Process Input
# -------------------------------

if user_input:

    # Reset messages
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful healthcare assistant."
        },
        {
            "role": "user",
            "content": user_input
        }
    ]

    try:

        # Get AI response
        response = ai.get_response(
            st.session_state.messages
        )

        # Save assistant response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

    except Exception as e:

        st.error(f"❌ Error: {e}")


# -------------------------------
# Display Chat
# -------------------------------

for msg in st.session_state.messages[1:]:

    if msg["role"] == "user":

        st.markdown(
            f"""
            <div style="
                background-color:#DFF5E1;
                padding:12px;
                border-radius:10px;
                margin:10px 0;
                font-family:sans-serif;
                max-width:90%;
            ">
                <strong>👤 You:</strong><br>
                {msg["content"]}
            </div>
            """,
            unsafe_allow_html=True,
        )

    elif msg["role"] == "assistant":

        st.markdown(
            f"""
            <div style="
                background-color:#F0F0F0;
                padding:12px;
                border-radius:10px;
                margin:10px 0;
                font-family:sans-serif;
                max-width:90%;
            ">
                <strong>🤖 Assistant:</strong><br>
                {msg["content"]}
            </div>
            """,
            unsafe_allow_html=True,
        )