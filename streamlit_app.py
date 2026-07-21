import streamlit as st
import requests
# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# Sidebar
# ==================================================

with st.sidebar:

    st.header("📂 Document Upload")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success("PDF Selected")

        st.write(f"**File Name:** {uploaded_file.name}")

        st.write(
            f"**File Size:** {round(uploaded_file.size / 1024, 2)} KB"
        )

        upload_button = st.button("Upload & Index")

        if upload_button:

            with st.spinner("Uploading and indexing PDF..."):

                try:

                    files = {
                        "file": (
                            uploaded_file.name,
                            uploaded_file,
                            "application/pdf"
                        )
                    }

                    response = requests.post(
                        "http://127.0.0.1:8000/upload",
                        files=files,
                        timeout=300
                    )

                    response.raise_for_status()

                    result = response.json()

                    st.session_state.pdf_uploaded = True
                    st.session_state.pdf_name = uploaded_file.name

                    st.success("PDF uploaded and indexed successfully!")

                except requests.exceptions.ConnectionError:

                    st.error(
                        "Unable to connect to the FastAPI server."
                    )

                except requests.exceptions.Timeout:

                    st.error(
                        "Upload timed out."
                    )

                except Exception as e:

                    st.error(f"Error: {e}")
            
        st.divider()

        st.write("### Backend Status")

        try:

            response = requests.get(
                "http://127.0.0.1:8000/",
                timeout=5
            )

            if response.status_code == 200:
                st.success("Backend Connected")

            else:
                st.error("Backend Not Ready")

        except Exception:

            st.error("Backend Offline")

            st.divider()

            st.write("### Features")

            st.markdown("""
            - 📄 Chat with PDF
            - 🤖 RAG Pipeline
            - ⚡ FastAPI Backend
            - 💬 Streamlit Interface
            """)

            st.divider()

            st.caption("Day 26 - PDF Upload")

        st.divider()

        if st.button("🗑️ Clear Chat"):

            st.session_state.messages = []

            st.success("Chat history cleared.")

            st.rerun()
        if st.button("📄 Upload Another PDF"):

            st.session_state.pdf_uploaded = False
            st.session_state.pdf_name = ""
            st.session_state.messages = []

            st.rerun()

# ==================================================
# Session State
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pdf_uploaded" not in st.session_state:
    st.session_state.pdf_uploaded = False

if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = ""
    
# ==================================================
# Main Page
# ==================================================


st.title("PDF RAG Chatbot")

st.write(
    """
Welcome to the PDF RAG Chatbot.

Upload a PDF and ask questions about its contents.
"""
)

st.divider()
st.info(
    """
**How to use**

1. Upload a PDF from the sidebar.
2. Wait until indexing completes.
3. Ask questions about your document.
4. Use **Clear Chat** to remove the conversation.
"""
)

if st.session_state.pdf_uploaded:

    st.success(
        f"Active Document: {st.session_state.pdf_name}"
    )

else:

    st.warning(
        "Please upload and index a PDF before asking questions."
    )

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
prompt = st.chat_input(
    "Ask a question...",
    disabled=not st.session_state.pdf_uploaded
)

if prompt:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.write(prompt)

    # Call FastAPI
    try:

        with st.spinner("Generating answer..."):

            api_response = requests.post(
                "http://127.0.0.1:8000/ask",
                json={"query": prompt},
                timeout=60
            )

            api_response.raise_for_status()

            response = api_response.json()["answer"]

    except requests.exceptions.ConnectionError:

        response = (
            "Unable to connect to the FastAPI server. "
            "Please make sure the backend is running."
        )

    except requests.exceptions.Timeout:

        response = "The request timed out."

    except Exception as e:

        response = f"Error: {e}"

    # Store assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    # Display assistant response
    with st.chat_message("assistant"):
        st.write(response)