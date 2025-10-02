import streamlit as st
import tempfile
from unstructured.partition.auto import partition
from langchain_ollama import OllamaLLM
from langchain_text_splitters import TokenTextSplitter

# Function to extract text from uploaded file
def extract_text(file) -> str:
    with tempfile.NamedTemporaryFile(delete=False, suffix=file.name) as tmp:
        tmp.write(file.getbuffer())
        tmp_path = tmp.name

    elements = partition(filename=tmp_path)
    return "\n".join([el.text for el in elements if el.text])

# Streamlit UI
st.set_page_config(page_title="Document Summarizer", layout="wide")
st.title("Document Summarizer")
st.write("Upload a PDF, Word, or TXT file and get a concise summary.")

# File upload
uploaded_file = st.file_uploader("Choose a file", type=["pdf", "docx", "doc", "txt"])

if uploaded_file is not None:
    with st.spinner("Extracting text..."):
        text = extract_text(uploaded_file)

    st.subheader("Extracted Text Preview:")
    st.text_area("Output", text[:2000], height=200)

    # Split long text into chunks
    splitter = TokenTextSplitter(
        chunk_size=1000,  
        chunk_overlap=100
    )
    chunks = splitter.split_text(text)

    llm = OllamaLLM(model="llama3", temperature=0)

    # Summarize each chunk
    summaries = []
    with st.spinner("Summarizing document..."):
        for chunk in chunks:
            prompt = f"""
            Summarize the following text in 3-5 sentences, keeping only the most important information:

            {chunk}
            """
            result = llm.invoke(prompt)
            summaries.append(result)

    # Final summary (summarize the summaries)
    final_summary_prompt = f"""
    Combine the following partial summaries into a single concise summary (5-7 sentences max):

    {" ".join(summaries)}
    """
    final_summary = llm.invoke(final_summary_prompt)

    st.subheader("Final Summary")
    st.write(final_summary)
