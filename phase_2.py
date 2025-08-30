# Phase 1 libraries
import warnings
import logging
import os
import streamlit as st

# Phase 2 libraries (Gemini)
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# Set your Google API key (better to store in environment variables in production)
os.environ["GOOGLE_API_KEY"] = "YOUR_API_KEY_HERE"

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

# User input
prompt = st.chat_input('Pass your prompt here')

if prompt:
    # Show user message
    st.chat_message('user').markdown(prompt)
    st.session_state.messages.append({'role': 'user', 'content': prompt})

    # Gemini system prompt
    gemini_sys_prompt = ChatPromptTemplate.from_template(
        """You are very smart at everything. 
        You always give the best, most accurate, and most precise answers. 
        Answer the following question directly without small talk: {user_prompt}"""
    )

    # Initialize Gemini model
    gemini_chat = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        api_key=os.environ["GOOGLE_API_KEY"]
    )

    # Create chain
    chain = gemini_sys_prompt | gemini_chat | StrOutputParser()

    # Get response
    response = chain.invoke({"user_prompt": prompt})

    # Display AI message
    st.chat_message('assistant').markdown(response)
    st.session_state.messages.append({'role': 'assistant', 'content': response})
