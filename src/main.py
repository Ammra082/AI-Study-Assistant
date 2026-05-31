import streamlit as st
import os
from qa_chain import get_qa_chain
from embeddings import create_vector_store
from langchain_core.messages import HumanMessage, AIMessage

# --- UI Setup ---
st.set_page_config(page_title="AI Study Assistant", page_icon="📚", layout="wide")
st.title("📚 SmartDocs AI Study Assistant")
st.markdown(f"**Advanced Multi-Source Study Partner")

# --- Sidebar ---
with st.sidebar:
    st.header("📂 Document Control")
    # New: Show which files are currently in the data folder
    if os.path.exists("data"):
        files = os.listdir("data")
        st.write(f"Files found: {len(files)}")
        for f in files:
            st.caption(f"• {f}")
    
    st.divider()
    
    if st.button("🔄 Update Knowledge Base"):
        with st.spinner("Indexing Midterm/Final notes..."):
            create_vector_store()
            st.success("Knowledge Base Updated!")
            st.rerun()

    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.session_state.messages = []
        st.rerun()

# --- Logic ---
if not os.path.exists("vectorstore"):
    st.info("⚠️ Please click 'Update Knowledge Base' to process your EDA/InfoSec PDFs.")
else:
    # Initialize Chain once
    if "qa_chain" not in st.session_state:
        st.session_state.qa_chain = get_qa_chain()
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User Input
    if prompt := st.chat_input("Ask about your notes..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Consulting notes..."):
                # CRITICAL: Match the keys used in qa_chain.py
                response = st.session_state.qa_chain.invoke({
                    "input": prompt,
                    "chat_history": st.session_state.chat_history
                })
                
                answer = response["answer"]
                st.markdown(answer)
                
                # Optional: Show which PDF parts were used
                if "context" in response:
                    with st.expander("🔍 See source references"):
                        for doc in response["context"]:
                            st.write(f"- {os.path.basename(doc.metadata.get('source', 'Note'))}")

        # Update History
        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.session_state.chat_history.extend([
            HumanMessage(content=prompt),
            AIMessage(content=answer),
        ])