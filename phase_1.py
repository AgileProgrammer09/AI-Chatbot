# Part 1: Setup a Streamlit UI
import warnings
import logging

import streamlit as st

# Disable warnings and info logs
warnings.filterwarnings("ignore")
logging.getLogger("transformers").setLevel(logging.ERROR)

st.title('Ask Chatbot!')
# Setup a session state variable to hold all the old messages
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Display all the historical messages
for message in st.session_state.messages:
    st.chat_message(message['role']).markdown(message['content'])

prompt = st.chat_input('Pass your prompt here')

if prompt:
    st.chat_message('user').markdown(prompt)
    # Store the user prompt in state
    st.session_state.messages.append({'role':'user', 'content': prompt})
    response = "I am your assistant"
    st.chat_message('assistant').markdown(response)
    st.session_state.messages.append(
            {'role':'assistant', 'content':response})













































# import os
# import streamlit as st
# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate
# from auth import register_user, login_user  # Your custom auth functions
# import warnings
# import logging

# # Disable warnings
# warnings.filterwarnings("ignore")
# logging.getLogger("transformers").setLevel(logging.ERROR)

# load_dotenv()
# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# # --- LOGIN / REGISTER SYSTEM ---
# if "authenticated" not in st.session_state:
#     st.session_state.authenticated = False

# if not st.session_state.authenticated:
#     st.subheader("Login or Register")

#     auth_choice = st.radio("Choose:", ["Login", "Register"])

#     if auth_choice == "Register":
#         new_user = st.text_input("New Username")
#         new_pass = st.text_input("New Password", type="password")
#         if st.button("Register"):
#             if register_user(new_user, new_pass):
#                 st.success("Registered successfully! Please login.")
#             else:
#                 st.error("Username already exists!")

#     elif auth_choice == "Login": # Login
#         username = st.text_input("Username")
#         password = st.text_input("Password", type="password")
#         if st.button("Login"):
#             if login_user(username, password):
#                 st.session_state.authenticated = True
#                 st.success(f"Welcome {username}!")
#             else:
#                 st.error("Invalid login details")
#                 st.stop()

# # --- MAIN CHATBOT INTERFACE ---
# st.title("Ask ZapBot!")

# # Keep track of chat messages
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # Show old messages
# for msg in st.session_state.messages:
#     st.chat_message(msg["role"]).markdown(msg["content"])

# # Get user question
# user_input = st.chat_input("Type your question here...")

# if user_input:
#     # Show user message & save it
#     st.chat_message("user").markdown(user_input)
#     st.session_state.messages.append({"role": "user", "content": user_input})

#     # Prepare chat history for AI
#     history_text = "\n".join(
#         [f"{m['role']}: {m['content']}" for m in st.session_state.messages]
#     )

#     # Make AI prompt
#     prompt_template = ChatPromptTemplate.from_template("""
#     You are a helpful assistant.
#     Continue the conversation based on the history below.

#     History:
#     {history}

#     User: {user_prompt}
#     """)

#     # Call Google Gemini AI
#     gemini = ChatGoogleGenerativeAI(model="gemini-1.5-flash", api_key=GOOGLE_API_KEY)

#     with st.spinner("Thinking..."):
#         response = gemini.invoke(
#             prompt_template.format_messages(history=history_text, user_prompt=user_input)
#         )

#     # Show AI answer & save it
#     answer = response.content
#     st.chat_message("assistant").markdown(answer)
#     st.session_state.messages.append({"role": "assistant", "content": answer})


