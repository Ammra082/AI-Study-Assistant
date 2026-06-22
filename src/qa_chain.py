import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# --- WORKING 2026 STABLE IMPORTS ---
from langchain_classic.chains import create_retrieval_chain, create_history_aware_retriever
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

load_dotenv()

def get_qa_chain():
    """
    Get a QA chain with a study assistant and retriever.
    This function sets up a study assistant with a retriever and a language model.
    It loads local embeddings, a vector store, and a Groq LLM, and creates a history-aware retriever and a QA prompt.
    """
    # 1. Load Local Embeddings
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    if not os.path.exists("vectorstore"):
        raise FileNotFoundError("❌ Vectorstore not found. Please run embeddings.py first.")

    # 2. Load Vectorstore (Optimized for multiple technical PDFs)
    vector_store = FAISS.load_local(
        "vectorstore", 
        embeddings, 
        allow_dangerous_deserialization=True
    )
    # k=5 ensures the AI finds enough context in dense EDA/InfoSec notes
    retriever = vector_store.as_retriever(search_kwargs={"k": 5})

    # 3. Setup Groq LLM
    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        groq_api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    )

    # 4. Contextualization Logic (Handling follow-up questions)
    context_system_prompt = (
        "Given a chat history and the latest user question, "
        "reformulate it into a standalone question that can be understood "
        "without the chat history."
    )
    context_prompt = ChatPromptTemplate.from_messages([
        ("system", context_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])
    
    history_aware_retriever = create_history_aware_retriever(llm, retriever, context_prompt)

    # 5. Main Study Assistant Prompt (Hand-tuned for your subjects)
    qa_system_prompt = (
        "You are Student's personal Study Assistant. Answer strictly based on the context provided. "
        "If the information is not there, say you don't know based on these notes. "
        "\n\nCapabilities:"
        "\n- If asked for flashcards: Create 5 challenging Q&A pairs from the notes."
        "\n- If asked for a summary: Provide a bulleted overview of the key topics."
        "\n\nContext: {context}"
    )
    qa_prompt = ChatPromptTemplate.from_messages([
        ("system", qa_system_prompt),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
    ])

    # 6. Assemble the Final Chain
    doc_chain = create_stuff_documents_chain(llm, qa_prompt)
    return create_retrieval_chain(history_aware_retriever, doc_chain)

if __name__ == "__main__":
    try:
        chain = get_qa_chain()
        print("✅ SUCCESS: The Study Assistant is ready for action!")
    except Exception as e:
        print(f"❌ Initialization Error: {e}")