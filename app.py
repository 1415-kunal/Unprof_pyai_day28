from fastapi import FastAPI, UploadFile, File, HTTPException
import os
import shutil
from models import QueryRequest
from rag_chain import get_answer

from create_vector_db import create_vector_db

app = FastAPI(
    title="PDF RAG API",
    description="Upload PDFs and create a FAISS vector database",
    version="1.0.0"
)

# Folder to store uploaded PDFs
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Welcome to the PDF RAG API 🚀",
        "status": "Running"
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """
    Upload a PDF, validate it, and create a FAISS vector database.
    """

    # Check if a file was selected
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file selected."
        )

    # Validate file extension
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    try:
        # Save uploaded file
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Check if uploaded PDF is empty
        if os.path.getsize(file_path) == 0:
            os.remove(file_path)

            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty."
            )

        # Create vector database
        chunk_count = create_vector_db(file_path)

        return {
            "message": "PDF uploaded and indexed successfully.",
            "filename": file.filename,
            "chunks_created": chunk_count
        }

    except HTTPException:
        raise

    except Exception as e:

        # Remove uploaded file if processing fails
        if os.path.exists(file_path):
            os.remove(file_path)

        raise HTTPException(
            status_code=500,
            detail=f"Error processing PDF: {str(e)}"
        ) 

@app.post("/ask")
def ask_question(request: QueryRequest):
    """
    Answer user questions using the indexed PDF.
    """

    # Validate query
    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty."
        )

    try:
        answer = get_answer(request.query)

        return {
            "question": request.query,
            "answer": answer
        }

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Vector database not found. Please upload a PDF first."
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating answer: {str(e)}"
        )