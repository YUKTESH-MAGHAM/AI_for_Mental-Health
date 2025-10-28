import streamlit as st
import requests

st.set_page_config(page_title="AI Mental Health Companion", page_icon="💬", layout="centered")

# --- Title and Description ---
st.title("💬 AI Mental Health & Motivation Companion")
st.markdown("""
Welcome! I'm your personal AI companion.  
Tell me how you're feeling today — I'll listen and try to help. 💛
""")

# --- Text Input ---
user_input = st.text_area("How are you feeling?", placeholder="Type your thoughts here...", height=120)

# --- Send Button ---
if st.button("Send"):
    if user_input.strip():
        with st.spinner("Analyzing your emotions..."):
            try:
                response = requests.post("http://127.0.0.1:8000/analyze", json={"text": user_input})
                data = response.json()
                emotion = data.get("emotion", "unknown")
                confidence = data.get("confidence", 0)

                st.success(f"**Detected Emotion:** {emotion.capitalize()} (Confidence: {confidence})")

                # --- Simple empathetic responses ---
                responses = {
                    "joy": "I'm so glad to hear that! Keep that positivity going ✨",
                    "sadness": "I'm sorry you’re feeling down. Would you like to try a small breathing exercise or journaling? 💛",
                    "anger": "It’s okay to feel angry sometimes. Taking a deep breath might help you cool off. 🌿",
                    "fear": "That sounds tough. Remember, you’re stronger than your fears. 💪",
                    "love": "Love and kindness make the world brighter — keep spreading it ❤️",
                    "surprise": "Wow! That must have been unexpected — how do you feel about it? 😲"
                }

                bot_reply = responses.get(emotion.lower(), "I'm here for you. Tell me more about how you’re feeling.")
                st.markdown(f"**Companion:** {bot_reply}")

            except Exception as e:
                st.error("⚠️ Could not connect to the backend. Please make sure FastAPI is running.")
    else:
        st.warning("Please type something before sending.")
