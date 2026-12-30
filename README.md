# AskGenAI RAG Engine

**Build a Retrieval-Augmented Generation (RAG) application from scratch using Python, Google Gemini, LangChain and ChromaDB.**

AskGenAI RAG Engine is a practical implementation of Retrieval-Augmented Generation that allows users to ask questions about PDF documents and receive context-grounded answers using a Large Language Model (LLM).

This project demonstrates the complete RAG workflow, from document ingestion and embedding generation to semantic retrieval and answer generation.

> **Project status:** Working MVP – Initial implementation.

## 1. What are we building?

Large Language Models have extensive general knowledge, but they do not automatically know the contents of your private documents.

Retrieval-Augmented Generation addresses this by retrieving relevant information from an external knowledge source and providing that information to an LLM as context.

This project implements a document-based RAG application with the following capabilities:

- Extract text from PDF documents.
- Clean extracted document content.
- Split documents into manageable text chunks.
- Generate semantic embeddings using Google Gemini.
- Store document chunks and embeddings in ChromaDB.
- Retrieve relevant chunks using semantic similarity.
- Generate context-grounded answers using Gemini.
- Acknowledge when the available documents do not contain sufficient information.

## 2. Architecture

The application consists of two primary workflows.

### Document indexing workflow

PDF Documents → Text Extraction → Text Cleaning → Chunking → Embedding Generation → ChromaDB

### Question answering workflow

User Question → Query Embedding → Semantic Retrieval → Context Construction → Gemini → Generated Answer

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Google Gemini | LLM-based answer generation |
| Gemini Embedding Model | Semantic embedding generation |
| LangChain Text Splitters | Document chunking |
| ChromaDB | Persistent vector storage |
| PyPDF | PDF text extraction |
| python-dotenv | Environment configuration |

### Models

- **Embedding model:** `gemini-embedding-001`
- **Generation model:** Configured through the `GEMINI_MODEL` environment variable.

## 4. Project Structure

```text
askgenai-rag-engine/
│
├── app/
│   ├── chunking/
│   │   ├── langchain_splitter.py
│   │   └── text_splitter.py
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   ├── embeddings/
│   │   ├── embedding_service.py
│   │   └── similarity.py
│   │
│   ├── ingestion/
│   │   ├── document_loader.py
│   │   └── text_cleaner.py
│   │
│   ├── llm/
│   │   ├── answer_generator.py
│   │   └── gemini_client.py
│   │
│   ├── rag/
│   │   └── rag_service.py
│   │
│   ├── retrieval/
│   │   └── retriever.py
│   │
│   └── vector_store/
│       └── chroma_store.py
│
├── documents/
│   └── sample.pdf
│
├── tests/
│
├── index_documents.py
├── main.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## 5. Prerequisites

Before running the application, ensure you have:

- Python 3.12 or a compatible Python version.
- Git.
- A Google AI Studio API key.
- Internet connectivity for Gemini API requests.

Obtain your API key from [Google AI Studio](https://aistudio.google.com/).

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd askgenai-rag-engine
```

### Step 2: Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create your local `.env` file using the supplied example:

```powershell
Copy-Item .env.example .env
```

Configure the following values in `.env`:

```env
GEMINI_API_KEY=your_google_ai_studio_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Use a Gemini model available to your account.

**Security:** Never commit your actual `.env` file or expose your API key in source code.

## 7. Index Documents

Place your PDF documents inside the `documents/` directory.

The initial implementation uses `documents/sample.pdf` as its demonstration document.

Run:

```powershell
python index_documents.py
```

The indexing process performs:

1. PDF text extraction.
2. Document cleaning.
3. Text chunking.
4. Embedding generation.
5. Storage of chunks and embeddings in ChromaDB.

The vector database is persisted locally in the `chroma_db/` directory.

## 8. Run the RAG Application

After indexing the documents, start the application:

```powershell
python main.py
```

You can now ask questions about the indexed documents through the command-line interface.

Type `exit` to close the application.

## 9. Example Questions

Using the supplied ISRO sample document, try the following questions:

**Question 1:**

Which launch vehicles were developed by ISRO?

**Question 2:**

Explain the difference between PSLV and GSLV based on their capabilities.

**Question 3:**

What is ISRO's annual budget?

The application should retrieve relevant information for answerable questions and acknowledge when the indexed documents do not contain sufficient information.

## 10. Implementation Details

### Document Chunking

The project uses LangChain's `RecursiveCharacterTextSplitter`.

Initial configuration:

- Chunk size: 500 characters.
- Chunk overlap: 100 characters.

### Embeddings

The application uses Google's `gemini-embedding-001` model to convert document chunks and user questions into vector representations.

### Vector Storage

ChromaDB stores the generated embeddings alongside their corresponding text and metadata.

The collection uses cosine distance for similarity-based retrieval.

### Retrieval

The retriever generates an embedding for the user's question and searches ChromaDB for the five most relevant chunks.

### Answer Generation

The answer generator constructs a prompt containing the user question and retrieved document context.

Gemini is instructed to answer using the supplied context and acknowledge when sufficient information is unavailable.

## 11. Current Scope and Limitations

This repository represents an initial working RAG implementation and is intended as a learning and engineering reference.

Current limitations include:

- Demonstrated with a small PDF dataset.
- No dedicated automated RAG evaluation framework yet.
- No advanced reranking or hybrid retrieval.
- No production-grade authentication or multi-user support.
- No web-based user interface.
- No production deployment configuration.
- Source references are based on retrieved chunk metadata and prompt instructions; citation verification is not yet implemented.

These areas can be explored and improved in subsequent iterations.

## 12. Learning Outcomes

By exploring this project, you will understand:

- How a basic RAG architecture works.
- How documents are prepared for retrieval.
- How text embeddings represent semantic information.
- How vector databases support semantic search.
- How retrieved context is supplied to an LLM.
- Why retrieval quality and grounding matter in RAG applications.

## 13. Contributing

Suggestions, improvements and discussions are welcome.

If you identify an issue or have an idea to improve the implementation, feel free to open an issue or submit a pull request.

## 14. About AskGenAI

AskGenAI is focused on practical AI engineering, helping developers and architects understand, build, evaluate and apply real-world AI systems.

Explore more at [askgenai.in](https://askgenai.in/).

---

**Built as part of the AskGenAI Build Phase.**
