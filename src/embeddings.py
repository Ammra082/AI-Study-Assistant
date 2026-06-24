import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Path fix for local imports
sys.path.append(str(Path(__file__).parent))

from loaders import load_documents
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

def create_vector_store():
    """
    Creates a local vector store from documents in the data folder.

    Returns: 
    None 

    Note: The function does not include any non-trivial parameters, thus Args section is not included. Also, the function does not explicitly raise any exceptions, thus Raises section is not included.
    """
    # 1. Load Documents
    docs = load_documents("data")
    if not docs:
        print("❌ No documents found in /data folder.")
        return

    # 2. Split Text
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1200, chunk_overlap=200)
    split_docs = text_splitter.split_documents(docs)
    print(f"✅ Created {len(split_docs)} chunks.")

    # 3. Create Free Local Embeddings
    print("ℹ️ Loading local embedding model...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # 4. Save to FAISS
    vector_store = FAISS.from_documents(split_docs, embeddings)
    vector_store.save_local("vectorstore")
    print("✅ Vector store created and saved locally!")

if __name__ == "__main__":
    create_vector_store()