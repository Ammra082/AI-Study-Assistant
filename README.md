
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white"/>
  <img src="https://img.shields.io/badge/Groq-F55036?style=for-the-badge&logo=groq&logoColor=white"/>
  <img src="https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge&logo=meta&logoColor=white"/>
  <img src="https://img.shields.io/badge/HuggingFace-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black"/>
</p>

<h1 align="center">📚 SmartDocs — AI Study Assistant</h1>

<p align="center">
  <b>A blazing-fast, privacy-first RAG chatbot that turns your lecture PDFs into an interactive, conversational knowledge base.</b>
</p>

<p align="center">
  <i>Ask questions, generate flashcards, and get summaries from your own academic notes — all powered by Llama 3.3-70B via Groq.</i>
</p>

---

## ✨ Features

| Feature | Description |
|---|---|
| 🧠 **Intelligent RAG Pipeline** | Chunks, indexes, and retrieves from dense academic PDFs with precision |
| 💬 **History-Aware Conversations** | Remembers context so follow-up questions just work |
| ⚡ **Blazing-Fast Inference** | Llama 3.3-70B via Groq LPU — sub-second AI responses |
| 🔒 **Privacy-First Embeddings** | `all-MiniLM-L6-v2` runs **100% locally** — your documents never leave your machine during vectorization |
| 🃏 **Flashcard Generator** | Auto-generates Q&A pairs from any topic in your notes |
| 📝 **Smart Summarizer** | Produces bullet-point summaries of any lecture section |
| 🔍 **Source Transparency** | Shows exactly which PDF sections were used to answer each question |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Streamlit |
| **Orchestration** | LangChain + LangChain Classic |
| **LLM** | Llama 3.3-70B Versatile (via Groq Cloud) |
| **Vector Store** | FAISS (Facebook AI Similarity Search) |
| **Embeddings** | `all-MiniLM-L6-v2` (HuggingFace, local) |
| **Document Loaders** | PyPDF, python-docx, Unstructured |
| **Environment** | Python 3.10+ / Virtualenv |

---

## 📁 Project Structure

```text
AI-Study-Assistant/
├── src/
│   ├── main.py         # Streamlit UI & session management
│   ├── qa_chain.py     # RAG logic & history-aware retriever
│   ├── embeddings.py   # PDF processing & FAISS index builder
│   ├── loaders.py      # Multi-format document loaders
│   └── tools.py        # Flashcard & summarization tools
├── data/               # 📂 Place your PDF notes here (gitignored)
├── vectorstore/        # 🗄️ Auto-generated FAISS index (gitignored)
├── requirements.txt    # Project dependencies
├── .env.example        # Template for API key configuration
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10 or higher
- A free [Groq API Key](https://console.groq.com/)

---

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Study-Assistant.git
cd AI-Study-Assistant
```

### 2️⃣ Create & Activate a Virtual Environment

```bash
# Create
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (macOS / Linux)
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a `.env` file in the project root (use `.env.example` as a template):

```bash
cp .env.example .env
```

Open `.env` and add your key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> 🔑 Get your free key at [console.groq.com](https://console.groq.com/)

### 5️⃣ Add Your Documents

Place your lecture PDFs inside the `data/` folder:

```bash
data/
├── lecture_01.pdf
├── midterm_notes.pdf
└── final_review.pdf
```

### 6️⃣ Build the Knowledge Base

```bash
python src/embeddings.py
```

This indexes all your PDFs into a local FAISS vector store.

### 7️⃣ Launch the App

```bash
streamlit run src/main.py
```

Open your browser and navigate to `http://localhost:8501` 🚀

---

## 💡 Usage Examples

Once the app is running, try asking:

- *"Summarize the key concepts from the Information Security notes."*
- *"Create 5 flashcards on Exploratory Data Analysis."*
- *"What are the main topics covered in the AI History PDF?"*
- *"Explain the difference between supervised and unsupervised learning based on my notes."*

You can also click **"Update Knowledge Base"** in the sidebar to re-index after adding new PDFs.

---

## 🔄 How It Works

```
User Question
      │
      ▼
History-Aware Retriever  ──►  FAISS Vector Store (local)
      │                              │
      │                    Semantic Search (top-k chunks)
      │                              │
      ▼                              ▼
  Chat History          Relevant Document Context
      │                              │
      └──────────────┬───────────────┘
                     ▼
            Groq LLM (Llama 3.3-70B)
                     │
                     ▼
            Grounded, Cited Answer
```

1. **Ingest**: PDFs are loaded, chunked (`1200` tokens, `200` overlap), and embedded locally.
2. **Retrieve**: On each query, the top-5 most semantically relevant chunks are fetched from FAISS.
3. **Generate**: The LLM synthesizes an answer grounded strictly in your notes.
4. **Remember**: Full chat history is maintained so follow-up questions retain context.

---

## 🚧 Roadmap

- [ ] Web UI for drag-and-drop PDF uploads
- [ ] Support for `.docx` and `.pptx` slide notes
- [ ] Multi-user session isolation
- [ ] Export chat history as PDF study guide
- [ ] HuggingFace Spaces deployment

---

## 🤝 Contributing

Contributions are welcome! If you have suggestions or find a bug, feel free to open an issue or submit a pull request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Ammara Tariq**
*BS Data Science — 7th Semester*
*Department of Data Science & AI, KFUEIT*

<p align="left">
  <a href="https://github.com/YOUR_USERNAME"><img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white"/></a>
  <a href="https://linkedin.com/in/YOUR_PROFILE"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
</p>

---

<p align="center">Made with ❤️ and a lot of chai ☕</p>
