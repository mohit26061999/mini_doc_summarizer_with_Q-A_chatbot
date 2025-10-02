DocSummarizer – AI-Powered Document Summarizer

DocSummarizer is an AI-powered assistant that allows users to upload PDF, Word, or TXT files and instantly generate concise summaries.
Using Ollama LLMs, it extracts key insights from long documents and presents them in an easy-to-read format.

Features

Upload PDF, DOCX, or TXT files

Extract text automatically with Unstructured

Split long documents into chunks for better processing

Summarize each chunk and combine into a final summary

Powered by Ollama LLMs (LLaMA 3)

Tech Stack

Frontend/UI: Streamlit

LLM: Ollama (LLaMA 3)

Text Processing: LangChain + Unstructured

Installation
git clone https://github.com/mohit26061999/mini_doc_summarizer_with_Q-A_chatbot.git
cd DocSummarizer
pip install -r requirements.txt

Usage

Run the app with:

streamlit run app.py


Upload your document and get a summary in just a few seconds 🚀

Challenges Faced

While building this project, I came across a few challenges:

Handling Large Documents – Directly summarizing big files caused incomplete responses. To solve this, I split the text into smaller chunks using TokenTextSplitter and then combined partial summaries into a final summary.

Environment Path Issues – At first, Streamlit was looking for Python in an old virtual environment path, causing launch failures. Reinstalling Streamlit inside the correct venv and running with python -m streamlit run app.py fixed it.

Text Extraction Variability – The unstructured library sometimes gave inconsistent results depending on the document type. I tested with PDF, DOCX, and TXT files to make sure extraction worked reliably.
Deployment – I haven’t deployed the app yet, but with some guidance, I can easily deploy it on Hugging Face Spaces or Streamlit Cloud. This would make the chatbot accessible online without local setup.