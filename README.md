# RAG Document Analyzer

RAG Document Analyzer is a Streamlit-based application that lets users upload PDF documents and ask questions about them using retrieval-augmented generation (RAG). The system reads the document, splits it into meaningful chunks, stores them in a FAISS vector database, and uses Google Gemini to generate answers grounded in the uploaded content.

This project is especially useful for reviewing legal, technical, financial, or contract documents where users need quick, context-aware answers from a specific PDF rather than relying on general knowledge.

## Key Features

- Upload a PDF document through a simple web interface
- Extract and chunk document content for semantic search
- Build and save a FAISS vector index for fast retrieval
- Query the document using natural language questions
- Receive answers that are based on the uploaded document context

## Project Workflow

1. The user uploads a PDF.
2. The document is loaded and split into smaller text chunks.
3. Embeddings are generated using Google Gemini.
4. The chunks are stored in a FAISS index.
5. The user asks a question and the app retrieves the most relevant chunks before generating an answer.

## Screenshots

Here are a few screenshots of the application interface:

![Application UI](Assets/UI.png)

![Document Analysis Output](Assets/Output_2.png)

## Project Structure

- app.py - Streamlit web interface
- rag.py - PDF loading, chunking, vector DB creation, and answer generation logic
- requirements.txt - Python dependencies
- faiss_index/ - Saved FAISS vector index files
- uploaded_document.pdf - Sample uploaded PDF used by the app
- Assets/ - Screenshots for documentation

## Requirements

Make sure you have Python 3.10+ installed.

## Setup

1. Navigate to the project folder:
   ```bash
   cd /Users/pratik/Downloads/GENAI/RAG\ Document\ Analyzer
   ```

2. Activate the virtual environment:
   ```bash
   source env/bin/activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a .env file in the project root and add your Google API key:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   ```

## Run the App

Start the app with:

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal, usually http://localhost:8501.

## Notes

- This application depends on Google Gemini for embeddings and answer generation.
- A valid Google API key is required for the app to work.
- The uploaded PDF is processed and indexed locally in the FAISS folder for retrieval.
