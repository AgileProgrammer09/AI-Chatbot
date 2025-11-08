import os
import streamlit as st
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate


from auth import register_user, login_user
from chat_history import save_message


# from file_uploader import upload_and_process_file

# Load .env file
load_dotenv()

import base64

def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

# File in SAME folder as phase_3.py
img_base64 = get_base64_of_bin_file("Jarvis.jpg")

st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&display=swap');

    /* Body background */
    html, body, [data-testid="stAppViewContainer"] {{
        background-image: url("data:image/jpg;base64,{img_base64}");
        background-size: contain;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
        color: #00f6ff;
        font-family: 'Orbitron', sans-serif;
    }}

    /* Light overlay for content area with stronger neon glow */
    .main {{
        background-color: rgba(255, 255, 255, 0.7);
        padding: 20px;
        border-radius: 10px;
        box-shadow:
            0 0 30px 10px #00f6ff,
            0 0 60px 20px rgba(0, 246, 255, 0.7),
            inset 0 0 40px 15px rgba(0, 246, 255, 0.5);
        transition: box-shadow 0.3s ease-in-out;
    }}

    /* Add neon glow on headings */
    h1, h2, h3, h4 {{
        color: #00f6ff;
        text-shadow:
            0 0 10px #00f6ff,
            0 0 20px #00f6ff,
            0 0 30px #00f6ff,
            0 0 40px #00f6ff;
    }}
    </style>
""", unsafe_allow_html=True)




# AUTHENTICATION 
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "username" not in st.session_state:
    st.session_state.username = None

if not st.session_state.authenticated:
    st.subheader("Login or Register")
    auth_choice = st.radio("Choose:", ["Login", "Register"])

    if auth_choice == "Register":
        new_user = st.text_input("New Username")
        new_pass = st.text_input("New Password", type="password")
        if st.button("Register"):
            if register_user(new_user, new_pass):
                st.success("Registration successfully! Please login.")
            else:
                st.error("Username already exist!")

    elif auth_choice == "Login":
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if login_user(username, password):
                st.session_state.authenticated = True
                st.session_state.username = username  
                st.success(f"Welcome {username}!")
                st.rerun() # 🔹 Force page refresh

            else:
                st.error("Invalid username or password")

    st.stop()








import requests

API_BASE = "http://localhost:8000"  # Adjust port if needed

def get_all_chats():
    r = requests.get(f"{API_BASE}/all_chats")
    r.raise_for_status()
    return r.json()

def get_chat_history(chat_id):
    r = requests.get(f"{API_BASE}/chat_history/{chat_id}")
    r.raise_for_status()
    return r.json()

def create_new_chat(name="New Chat"):
    r = requests.post(f"{API_BASE}/new_chat", json={"name": name})
    r.raise_for_status()
    return r.json()
#  SIDEBAR 
st.sidebar.title("💬 Chat History")
if "current_chat_id" not in st.session_state:
    st.session_state.current_chat_id = None

# List all chats
chats = get_all_chats()

def get_chat_label(chat, idx):
    if 'name' in chat and chat['name']:
        return chat['name']
    else:
        return f"Chat {idx+1}"

chat_options = {
    get_chat_label(chat, idx): chat['id']
    for idx, chat in enumerate(chats)
}

chat_names = list(chat_options.keys())

selected = st.sidebar.radio(
    "Select a chat",
    chat_names,
    index=0 if chat_names else None,
    key="chat_select"
)

# Use a text_input outside the button, to persist value between reruns
new_chat_name = st.sidebar.text_input("Chat Name (optional)", value="New Chat")
if st.sidebar.button("➕ Start New Chat"):
    new_chat = create_new_chat(name=new_chat_name)
    st.session_state.current_chat_id = new_chat['id']
    st.session_state.messages = []
    st.experimental_rerun()
else:
    # Set current chat based on radio
    if selected:
        st.session_state.current_chat_id = chat_options[selected]
        # Load chat history:
        st.session_state.messages = [
            {"role": msg['sender'], "content": msg['content']}
            for msg in get_chat_history(st.session_state.current_chat_id)
        ]


st.title('Ask Thinkron!')
message = st.chat_message("👽")
message.write("Hello human 👋, I am Thinkron, your AI assistant. How can I help you today?")

# Chat history
if 'messages' not in st.session_state:
    st.session_state.messages = []


# Display past messages
for message in st.session_state.messages:
    st.chat_message(message['role']).markdown(message['content'])

# User input
prompt = st.chat_input('Type your question here...',accept_file=True, file_type=["jpg", "jpeg", "png", "pdf"])

if prompt:
    text = prompt.text if hasattr(prompt, "text") else prompt
    st.chat_message('user').markdown(text)
    st.session_state.messages.append({'role': 'user', 'content': text})
    save_message(st.session_state.username, 'user', text)



# from gtts import gTTS
# import io
# import whisper  

# audio_value = st.audio_input("Record a voice message for the chatbot")

# if audio_value:
#     with open("temp_audio.wav", "wb") as f:
#         f.write(audio_value.getbuffer())

#     # Run Whisper to transcribe
#     model = whisper.load_model("base")
#     transcribed = model.transcribe("temp_audio.wav")
#     user_text = transcribed["text"]
#     st.write("You said:", user_text)

#     bot_reply = f"You asked: {user_text}"

#     tts = gTTS(bot_reply, lang='en')
#     audio_bytes = io.BytesIO()
#     tts.write_to_fp(audio_bytes)
#     audio_bytes.seek(0)
#     st.audio(audio_bytes, format='audio/mp3')





import streamlit as st
from gtts import gTTS
import io

text = st.text_input("Say something (as text for test):")
if text:
    tts = gTTS(text, lang='en')
    audio_bytes = io.BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)
    st.audio(audio_bytes, format='audio/mp3')




import time

def animated_text_display(text, delay=0.01):
    placeholder = st.empty()  
    displayed = ""
    
    for char in text:
        displayed += char
        placeholder.markdown(displayed)  
        time.sleep(delay)  

if prompt:
    # Show user message
    st.chat_message('user').markdown(prompt)
    st.session_state.messages.append({'role': 'user', 'content': prompt})
    save_message(st.session_state.username, 'user', prompt)

    # Build chat history
    chat_history = "\n".join(
        [f"{msg['role']}: {msg['content']}" for msg in st.session_state.messages]
    )

    # System prompt with history
    sys_prompt = ChatPromptTemplate.from_template(
        """You are a highly knowledgeable assistant.
        Continue the conversation based on the history below.
        
        History:
        {history}

        User: {user_prompt}"""
    )

    # Initialize Gemini
    gemini_chat = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        api_key=os.environ["GOOGLE_API_KEY"]
    )

    # Show loading animation & get response
    with st.spinner("Thinking..."):
        response = gemini_chat.invoke(
            sys_prompt.format_messages(history=chat_history, user_prompt=prompt)
        )
        answer = response.content

    # Display assistant message with animation
    animated_text_display(answer)
    st.session_state.messages.append({'role': 'assistant', 'content': answer})
    save_message(st.session_state.username, 'assistant', answer)










