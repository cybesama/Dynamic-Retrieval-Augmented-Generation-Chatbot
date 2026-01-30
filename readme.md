# 🧠 Echo RAG: Dynamic Retrieval-Augmented Generation Chatbot

> A powerful, general-purpose RAG chatbot that allows users to **upload their own PDF documents** and instantly chat with them using the Mistral Model via Groq.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![LangChain](https://img.shields.io/badge/Framework-LangChain-green)
![FAISS](https://img.shields.io/badge/Vector%20DB-FAISS-yellow)

## 🚀 Project Overview

**Echo RAG** is a complete Retrieval-Augmented Generation (RAG) system. Unlike static chatbots, Echo RAG features a **dynamic ingestion pipeline**: users can upload a new PDF via the sidebar, and the system immediately chunks, embeds, and adds it to the vector database without restarting.

The solution is divided into three clearly defined phases:

### ✅ Phase 1 — Dynamic Data Ingestion & Vectorization
We prepare the knowledge base dynamically based on user input.

1.  **User Upload:** Users upload a PDF file directly through the Streamlit Sidebar.
2.  **Text Extraction:** The system uses `PyPDFLoader` to extract raw text from the uploaded file.
3.  **Chunking:** The text is split into manageable pieces to fit context windows.
    * *Chunk Size:* 1000 characters
    * *Overlap:* 200 characters (Preserves context between chunks)
4.  **Embedding & Storage:**
    * Generates vector embeddings using `all-MiniLM-L6-v2`.
    * Stores vectors in a local **FAISS** index for millisecond-latency retrieval.

### 🧠 Phase 2 — The RAG Brain (LLM Integration)
Once the data is indexed, we connect the memory to the intelligence.

1.  **Retrieval Mechanism:** When a user asks a question, the system searches the FAISS database for the top 3 most relevant document chunks.
2.  **LLM Integration (Groq API):**
    * We use the **Mistral-7B** or **Llama3** model hosted on **Groq** for ultra-fast inference.
    * The retrieved chunks are fed into the LLM as "Context" to ground the answer in fact.

### 💬 Phase 3 — Frontend Interface
A clean, interactive web interface built with **Streamlit**.

* **Chat Interface:** Professional chat UI with distinct user/bot message bubbles.
* **Sidebar Control:** Dedicated area for uploading documents and viewing system status.
* **Context Display:** (Optional) Shows the user *which* part of the PDF was used to answer the question.

---

## 🧱 Tech Stack

| Component | Technology |
| :--- | :--- |
| **LLM** | Mistral / Llama3 (via **Groq API**) |
| **Vector DB** | FAISS (Facebook AI Similarity Search) |
| **Embeddings** | HuggingFace (`all-MiniLM-L6-v2`) |
| **Framework** | LangChain |
| **Frontend** | Streamlit |
| **PDF Engine** | PyPDFLoader |

---

## 🎯 Key Features

* **📄 Dynamic PDF Upload:** Add any document to your knowledge base instantly via the UI.
* **⚡ Blazing Fast:** Uses Groq API for near-instant LLM responses.
* **🔍 Semantic Search:** Retrieves answers based on *meaning*, not just keywords.
* **💾 Persistent Memory:** (Optional) Chat history is maintained during the session.
* **🛠️ Easy Setup:** Simple environment configuration.

---

## 🛠️ Installation & Usage

### 1. Clone the Repository
```bash
git clone [https://github.com/cybesama/Dynamic-Retrieval-Augmented-Generation-Chatbot.git])
cd Dynamic-Retrieval-Augmented-Generation-Chatbot

Built by pradeep dheenraj singh
