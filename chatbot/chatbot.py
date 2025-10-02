from langchain_ollama.llms import OllamaLLM
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
import streamlit as st

st.header("Random Question")

# Initialize model
model = OllamaLLM(model="llama3", temperature=0)

# Initialize chat history in session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        SystemMessage(content="You are a helpful AI assistant.")
    ]

# Input form
with st.form(key="question_form", clear_on_submit=True):
    user_input = st.text_input("Enter your Question:", key="user_input")
    submit = st.form_submit_button("Submit")

if submit:
    if user_input.lower() == "exit":
        st.write("Exiting... (reload app to start again)")
    else:
        # user message to history
        st.session_state.chat_history.append(HumanMessage(content=user_input))

        # model response
        result = model.invoke(st.session_state.chat_history)

        # AI response to history
        st.session_state.chat_history.append(AIMessage(content=result ))

# Display conversation
for msg in st.session_state.chat_history:
    if isinstance(msg, HumanMessage):
        st.write(f"You: {msg.content}")
    elif isinstance(msg, AIMessage):
        st.write(f"AI: {msg.content}")
