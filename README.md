# Day 27 – Environment & Security

## Objective

Prepare the application for deployment by improving security and organizing the project using industry-standard practices.

---

## What Was Implemented

### 1. Environment Variable Management

* Installed the `python-dotenv` package.
* Created a `.env` file to securely store sensitive information.
* Moved the Google Gemini API key from the source code to the `.env` file.
* Loaded environment variables using `load_dotenv()`.

Example:

```env
GOOGLE_API_KEY=your_google_api_key
```

---

### 2. Secure API Key Handling

The application now reads the API key using:

```python
import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
```

A validation check was also added to ensure the application displays a clear error if the API key is missing.

---

### 3. Updated `.gitignore`

Added important files and folders to `.gitignore` to prevent sensitive or unnecessary files from being committed to Git.

Ignored files include:

* `.env`
* `__pycache__/`
* `venv/`
* `uploads/`
* `vector_store/`
* `.vscode/`

---

### 4. Project Organization

The project structure was cleaned and organized for better maintainability.

```text
PDF_RAG_CHATBOT/
│
├── app.py
├── config.py
├── create_vector_db.py
├── models.py
├── rag.py
│
├── uploads/
├── vector_store/
├── tests/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

### 5. Dependency Management

Installed:

```text
python-dotenv
```

Updated the project dependencies using:

```bash
pip freeze > requirements.txt
```

---

### 6. Verification

Verified that:

* The application loads the API key successfully from the `.env` file.
* The FastAPI server starts without errors.
* The `/upload` endpoint creates the vector database successfully.
* The `/ask` endpoint generates answers using the securely loaded API key.
* The `.env` file is not tracked by Git.

---

## Outcome

After completing Day 27, the project:

* Stores API keys securely.
* Prevents accidental exposure of sensitive information.
* Follows Python deployment best practices.
* Has a cleaner and more maintainable project structure.
* Is better prepared for deployment to production environments.
