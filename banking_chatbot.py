

import streamlit as st
import pandas as pd
import openai
from langchain.llms import OpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

# Set OpenAI API key directly in code
openai.api_key = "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"

# Load sample banking data (replace with your CSV file path or database connection)
def load_data():
    data = pd.DataFrame({
        "account_number": ["12345", "67890"],
        "name": ["Alice", "Bob"],
        "balance": [2500.0, 1500.0]
    })
    return data


# Initialize LangChain LLM and conversation memory, passing API key directly
llm = OpenAI(temperature=0, openai_api_key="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")
memory = ConversationBufferMemory()
conversation = ConversationChain(llm=llm, memory=memory)

st.title("Banking Customer Support Chatbot (LangChain)")
st.write("Welcome! Ask me about your account balance or information.")

data = load_data()

# Chatbox UI
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_query = st.text_input("You:", "", key="user_query")
send = st.button("Send")

if send and user_query:
    # Optionally, you can add context from banking data to the prompt
    context = f"Banking data: {data.to_dict()}\n"
    prompt = context + user_query
    response = conversation.run(prompt)
    st.session_state.chat_history.append((user_query, response))
    st.session_state.user_query = ""  # Clear input

for user, bot in st.session_state.chat_history:
    st.markdown(f"**You:** {user}")
    st.markdown(f"**Chatbot:** {bot}")
