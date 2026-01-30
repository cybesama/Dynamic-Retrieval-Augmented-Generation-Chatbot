from diagrams import Diagram, Cluster, Edge
from diagrams.programming.language import Python
from diagrams.onprem.database import Postgresql
from diagrams.onprem.client import User
from diagrams.onprem.compute import Server
from diagrams.generic.storage import Storage

# OPTIONAL: You can customize the colors here
graph_attr = {
    "fontsize": "25",
    "bgcolor": "white"
}

# FIX: Removed the ":" from the name so Windows can save the file!
with Diagram("RAG System Upload vs Query Flow", show=False, graph_attr=graph_attr, direction="LR"):
    
    student = User("Student")

    with Cluster("Frontend (Streamlit)"):
        ui = Python("UI Interface")

    with Cluster("Backend (FastAPI)"):
        api = Server("Main Controller")

    # --- PIPELINE 1: KNOWLEDGE INGESTION (THE UPLOAD) ---
    with Cluster("Ingestion Pipeline (Upload Path)"):
        raw_pdf = Storage("PDF File")
        chunker = Python("Text Splitter")
        embedder_1 = Python("MiniLM Embedder")
        vector_db = Postgresql("FAISS Index")
        
        # Internal flow of ingestion
        raw_pdf >> Edge(color="firebrick") >> chunker 
        chunker >> Edge(color="firebrick") >> embedder_1 
        embedder_1 >> Edge(color="firebrick") >> vector_db

    # --- PIPELINE 2: GENERATION (THE QUERY) ---
    with Cluster("RAG Pipeline (Query Path)"):
        llm = Server("Llama-3 (Groq)")

    # ==========================================
    # FLOW 1: THE UPLOAD JOURNEY (RED LINES)
    # ==========================================
    # User drags file -> UI -> API -> Processing
    student >> Edge(label="1. Upload PDF", color="firebrick", style="bold") >> ui
    ui >> Edge(label="POST /upload", color="firebrick") >> api
    api >> Edge(label="Trigger Ingest", color="firebrick") >> raw_pdf

    # ==========================================
    # FLOW 2: THE CHAT JOURNEY (BLUE LINES)
    # ==========================================
    # User asks question -> UI -> API
    student >> Edge(label="2. Ask Question", color="darkblue", style="bold") >> ui
    ui >> Edge(label="POST /ask", color="darkblue") >> api
    
    # API coordinates the RAG Dance
    # Step A: Search Vector DB (Re-using the embedder node for logic)
    api - Edge(label="3. Embed & Search", color="darkblue") - embedder_1
    embedder_1 - Edge(label="4. Retrieve Top-K", color="darkblue", style="dashed") - vector_db
    
    # Step B: Generate Answer
    api >> Edge(label="5. Context + Prompt", color="darkblue") >> llm
    llm >> Edge(label="6. Answer", color="darkblue") >> api
    
    # Step C: Return to User
    api >> Edge(label="7. Display", color="darkblue") >> ui

print("Diagram Generated Successfully! Look for 'rag_system_upload_vs_query_flow.png'")