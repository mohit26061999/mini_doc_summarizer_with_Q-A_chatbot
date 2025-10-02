Random Question Chatbot – AI Assistant

This is a simple Streamlit-based chatbot powered by Ollama LLaMA 3.
It allows users to ask any random question and get AI-generated responses in a conversational format.

Features

Interactive chat interface using Streamlit

Maintains chat history in session state

Built on Ollama LLaMA 3 for intelligent responses

Easy exit option (type "exit") to restart session

Tech Stack

Frontend/UI: Streamlit

LLM: Ollama (LLaMA 3)

LangChain Components: HumanMessage, SystemMessage, AIMessage for conversation handling

Installation

Clone the repo and install dependencies:

git clone https://github.com/mohit26061999/mini_doc_summarizer_with_Q-A_chatbot.git
cd RandomQuestionChatbot
pip install -r requirements.txt

Usage

Run the app with:

streamlit run app.py


Then open the browser at:
http://localhost:8501

Ask any question and get an AI response 

Challenges Faced

While building this chatbot, I encountered a few challenges:

Maintaining Chat Context – Initially, the bot was answering only the last question without remembering previous ones. I solved this by storing chat history in Streamlit session state.

Response Consistency – Sometimes the model gave overly long or vague answers. To fix this, I adjusted the system prompt to make responses more concise and user-friendly.

Exit Handling – Implementing the "exit" command was tricky since the app kept appending messages. I handled it by resetting the session state when the exit keyword was detected.

Performance with Multiple Queries – Continuous queries slowed down responses, so I optimized message handling by clearing unnecessary logs.
Deployment – I haven’t deployed the app yet, but with some guidance, I can easily deploy it on Hugging Face Spaces or Streamlit Cloud. This would make the chatbot accessible online without local setup.