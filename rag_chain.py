import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate

from config import llm


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def get_answer(question: str):
    """
    Retrieve relevant context from the FAISS vector database
    and generate an answer using the LLM.
    """

    # Check if vector database exists
    if not os.path.exists("vector_store"):
        raise FileNotFoundError(
            "Vector database not found. Please upload a PDF first."
        )

    try:
        # Load vector database
        vector_db = FAISS.load_local(
            "vector_store",
            embeddings,
            allow_dangerous_deserialization=True
        )

        # Create retriever
        retriever = vector_db.as_retriever(
            search_kwargs={"k": 3}
        )

        # Retrieve relevant documents
        docs = retriever.invoke(question)

        # Handle no retrieved documents
        if not docs:
            return "I couldn't find any relevant information in the document."

        # Build context
        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        # Prompt
        prompt = PromptTemplate(
            template="""
You are a helpful AI assistant.

Answer ONLY from the provided context.

If the answer is not present, say:

"I couldn't find that information in the document."

Context:
{context}

Question:
{question}

Answer:
""",
            input_variables=["context", "question"]
        )

        # Create chain
        chain = prompt | llm

        # Generate response
        response = chain.invoke(
            {
                "context": context,
                "question": question
            }
        )

        return response.content

    except Exception as e:
        raise RuntimeError(
            f"Failed to generate answer: {str(e)}"
        )