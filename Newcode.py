# 🧠 Stress Prediction & Management Chatbot
# Developed by Mutcha Jashwah — Osmania University | MCA Mini Project 2025

import streamlit as st
from textblob import TextBlob
import random
import time
from gtts import gTTS
import tempfile
import os
import requests
from streamlit_lottie import st_lottie

# 🎨 Page Setup
st.set_page_config(page_title="🧠 Stress Management Chatbot", page_icon="🧘‍♀️", layout="wide")

# 🌈 Custom CSS Styling
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #d6eaf8, #fef9e7);
        font-family: 'Trebuchet MS', sans-serif;
    }
    .chat-bubble-user {
        background-color: #a9dfbf;
        padding: 10px 15px;
        border-radius: 15px;
        margin: 5px 0;
        text-align: right;
        color: black;
    }
    .chat-bubble-bot {
        background-color: #f9e79f;
        padding: 10px 15px;
        border-radius: 15px;
        margin: 5px 0;
        text-align: left;
        color: black;
    }
    </style>
""", unsafe_allow_html=True)


# 🪷 Load Lottie Animation
def load_lottie(url):
    try:
        r = requests.get(url)
        if r.status_code == 200:
            return r.json()
    except:
        return None


lottie_relax = load_lottie("https://assets7.lottiefiles.com/packages/lf20_h4th9ofg.json")

# 🗣️ Safe Text-to-Speech
def speak_text(text):
    """Convert text to speech safely without file lock issues."""
    try:
        tts = gTTS(text, lang="en", slow=False, tld="co.in")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
            tts.save(temp_file.name)
            st.audio(temp_file.name, format="audio/mp3")
        # wait briefly and then safely delete
        time.sleep(2)
        try:
            os.remove(temp_file.name)
        except PermissionError:
            pass
    except Exception as e:
        st.warning("🔇 Audio unavailable. Continuing without voice output.")
        print("TTS error:", e)


# 🧠 App Title & Introduction
st.title("🧘‍♀️ Stress Prediction & Management Chatbot")
st.write("Welcome! 🌿 Type how you feel, and I’ll help you manage stress through **sentiment analysis and relaxation tips.**")

# 🎬 Lottie Animation
if lottie_relax:
    st_lottie(lottie_relax, height=200, key="relax")

# 📚 Sidebar
st.sidebar.header("🪷 About This App")
st.sidebar.info("""
This intelligent chatbot uses **Natural Language Processing (NLP)** and **sentiment analysis**
to detect your stress level and offer helpful suggestions.

**Features:**
- 💬 Instant stress prediction  
- 🧘‍♀️ Relaxation advice  
- 🗣️ Voice output (text-to-speech)  
- 📊 Mood tracker  
""")

# Reset chat
if st.sidebar.button("🧹 Clear Chat"):
    st.session_state.messages = []
    st.session_state.mood_score = 0.5
    st.rerun()

# 🧩 Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "mood_score" not in st.session_state:
    st.session_state.mood_score = 0.5  # neutral

# 📝 User Input
st.markdown("### 💭 Type your message below:")
user_input = st.text_input("", placeholder="How are you feeling today?")

# 📊 Analyze and Respond
if st.button("Send") and user_input.strip() != "":
    blob = TextBlob(user_input)
    sentiment_score = blob.sentiment.polarity

    # Determine stress level & suggestion
    if sentiment_score < -0.2:
        stress_level = "😟 High Stress"
        suggestions = [
            "Take a deep breath and listen to soothing music.",
            "Go for a short walk to refresh your mind.",
            "Try talking with someone you trust about your feelings.",
        ]
        suggestion = random.choice(suggestions)
    elif -0.2 <= sentiment_score <= 0.2:
        stress_level = "😐 Moderate Stress"
        suggestions = [
            "Take short breaks between tasks.",
            "Drink water and relax your shoulders.",
            "Do a 5-minute meditation or stretching routine.",
        ]
        suggestion = random.choice(suggestions)
    else:
        stress_level = "😊 Low Stress"
        suggestions = [
            "You’re doing great! Keep your positive routine going.",
            "Maintain your calm mindset with regular breaks.",
            "Stay consistent with activities that make you happy.",
        ]
        suggestion = random.choice(suggestions)

    # Update mood tracker
    st.session_state.mood_score = (st.session_state.mood_score + (sentiment_score + 1) / 2) / 2

    # Add messages to chat
    st.session_state.messages.append(("You", user_input))
    bot_response = f"**Stress Level:** {stress_level}\n\n**Suggestion:** {suggestion}"
    st.session_state.messages.append(("Bot", bot_response))

    # Play bot voice response safely
    speak_text(f"Your stress level is {stress_level}. {suggestion}")


# 💬 Display Chat Conversation
st.markdown("### 💬 Chat History")
for sender, message in st.session_state.messages:
    if sender == "You":
        st.markdown(f"<div class='chat-bubble-user'><b>{sender}:</b> {message}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='chat-bubble-bot'><b>{sender}:</b> {message}</div>", unsafe_allow_html=True)

# 📈 Mood Tracker
st.markdown("---")
st.subheader("📊 Mood Tracker")

progress = min(max(st.session_state.mood_score, 0), 1)
st.progress(progress)

if progress < 0.3:
    st.error("😟 You seem stressed. Try taking a deep breath and short break.")
elif progress < 0.7:
    st.warning("🙂 You’re doing okay, but remember to relax often.")
else:
    st.success("😊 Great! You’re maintaining a calm and balanced mindset.")

# 🩵 Footer
st.markdown("---")
st.caption("Developed by **Mutcha Jashwah** — Osmania University | MCA Mini Project 2025")
