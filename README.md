# 📚 PDF RAG Chatbot

> A production-ready **Retrieval-Augmented Generation (RAG)** chatbot built with **FastAPI**, **Streamlit**, **LangChain**, **FAISS**, and **Google Gemini**. Upload any PDF, create a vector database, and ask natural language questions based on the document.

---

## ✨ Features

* 📄 Upload and process PDF documents
* 🔍 Semantic search using FAISS Vector Database
* 🤖 AI-powered question answering with Google Gemini
* ⚡ FastAPI backend with REST APIs
* 💬 Interactive Streamlit chat interface
* 🔒 Secure API key management using `.env`
* ✅ Input validation and graceful error handling
* 🧪 Unit testing with `pytest`
* 📖 Interactive Swagger API documentation

---

## 📸 Project Preview

### Streamlit Interface

* Upload PDF documents
* Chat with your document
* Conversation history
* Backend status monitoring

### FastAPI Backend

* Upload PDF endpoint
* Ask question endpoint
* Automatic vector database creation
* Interactive API documentation

---

# 🏗️ Project Architecture

```text
                ┌────────────────────┐
                │    Streamlit UI    │
                └─────────┬──────────┘
                          │
                    HTTP Requests
                          │
                ┌─────────▼──────────┐
                │    FastAPI API     │
                └─────────┬──────────┘
                          │
                ┌─────────▼──────────┐
                │    RAG Pipeline    │
                └─────────┬──────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
        ▼                 ▼                 ▼
 PDF Loader        FAISS Vector DB      Gemini LLM
```

---

# 🚀 Tech Stack

| Category        | Technology             |
| --------------- | ---------------------- |
| Backend         | FastAPI                |
| Frontend        | Streamlit              |
| LLM             | Google Gemini          |
| Framework       | LangChain              |
| Embeddings      | HuggingFace Embeddings |
| Vector Database | FAISS                  |
| Validation      | Pydantic               |
| Testing         | Pytest                 |
| Environment     | python-dotenv          |

---

# 📂 Project Structure

```text
PDF_RAG_CHATBOT/
│
├── app.py
├── config.py
├── create_vector_db.py
├── rag_chain.py
├── models.py
├── streamlit_app.py
│
├── uploads/
├── vector_store/
├── tests/
│   └── test_api.py
│
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/pdf-rag-chatbot.git

cd pdf-rag-chatbot
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

# ▶️ Run the Backend

```bash
uvicorn app:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

ReDoc Documentation

```
http://127.0.0.1:8000/redoc
```

---

# 💻 Run the Frontend

```bash
streamlit run streamlit_app.py
```

---

# 📄 How to Use

### Step 1

Start the FastAPI server.

### Step 2

Start the Streamlit application.

### Step 3

Upload a PDF document.

### Step 4

Wait until indexing is completed.

### Step 5

Ask questions about the uploaded document.

---

# 📡 API Endpoints

## Home

```http
GET /
```

Returns API status.

---

## Upload PDF

```http
POST /upload
```

Uploads a PDF and creates the FAISS vector database.

---

## Ask Question

```http
POST /ask
```

Example Request

```json
{
    "query": "What is Machine Learning?"
}
```

Example Response

```json
{
    "question": "What is Machine Learning?",
    "answer": "Machine Learning is..."
}
```

---

# 🧪 Testing

Run all tests

```bash
python -m pytest
```

Example Output

```text
=============================
3 passed
=============================
```

---

# 🛡️ Error Handling

The application gracefully handles:

* Empty PDF uploads
* Invalid file types
* Empty user queries
* Missing vector database
* Backend connection failures
* Corrupted PDF files
* Unexpected runtime exceptions

---

# 📌 Future Improvements

* Multi-PDF support
* Chat history persistence
* Docker deployment
* User authentication
* Cloud vector database
* Conversation memory
* PDF summarization
* Source citations

---

# 👨‍💻 Author

**Kunal Walunj**

Artificial Intelligence & Data Science Engineering Student

Python • Machine Learning • Generative AI • FastAPI • Streamlit

---

# ⭐ If you found this project helpful, consider giving it a star on GitHub!
