
from dotenv import load_dotenv
load_dotenv()

import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_google_genai import  GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

def build_vector_db(pdf_path: str) -> FAISS:

    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-2-preview",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    vector_db = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    vector_db.save_local("faiss_index")

    return vector_db


def answer_query(vector_db: FAISS, query: str, k: int = 2) -> str:
    documents = vector_db.similarity_search(query=query, k=k)
    context = ""

    for doc in documents:
        context += doc.page_content + "\n"

    prompt = f"""
You are an expert Healthcare Document Analysis Assistant.

Answer ONLY from the provided medical context.

Rules:
- Do not use outside knowledge or guess.
- If the answer is not available, say: "The information is not available in the provided medical records."
- Preserve the original medical meaning.
- Mention the relevant section (Patient Information, Medical History, Lab Report, Diagnosis, Prescription, Doctor's Advice, etc.).
- Combine information from multiple sections if needed.
- Keep medicine names, dosages, and lab values exactly as given.
- Use clear markdown with bullet points or tables when appropriate.

Medical Context:
{context}

Patient Question:
{query}
"""

    result = llm.invoke(prompt)
    return result.content