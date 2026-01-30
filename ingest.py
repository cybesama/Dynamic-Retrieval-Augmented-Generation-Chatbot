import os
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


DATA_PATH = "data/"
DB_FAISS_PATH = "faiss_index_gernal_bot"

def create_vector_db():
    
    if not os.path.exists(DATA_PATH):
        os.makedirs(DATA_PATH)
        print(f"⚠️ Created missing folder: {DATA_PATH}")
        print("Please put your PDFs in the 'data' folder and run this script again.")
        return False

    if not os.listdir(DATA_PATH):
        print(f"⚠️ The '{DATA_PATH}' folder is empty! Put 'rulebook.pdf' here.")
        return False

    print(f"📂 Loading PDFs from '{DATA_PATH}'...")
    
    loader = DirectoryLoader(DATA_PATH, glob="./*.pdf", loader_cls=PyPDFLoader)
    documents = loader.load()
    
    print(f"📄 Found {len(documents)} document pages.")

   
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = text_splitter.split_documents(documents)
    
    print(f"🧩 Created {len(chunks)} text chunks.")

    
    print("🧠 Generating Embeddings (this may take a moment)...")
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    db = FAISS.from_documents(chunks, embeddings)
    
    
    db.save_local(DB_FAISS_PATH)
    print(f"✅ Success! Vector Database saved to '{DB_FAISS_PATH}'")
    return True

if __name__ == "__main__":
    
    create_vector_db()