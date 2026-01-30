import os
from dotenv import load_dotenv
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY") 


DB_FAISS_PATH = "faiss_index_gernal_bot"

os.environ["GROQ_API_KEY"] = api_key

def load_db():
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    db = FAISS.load_local(DB_FAISS_PATH, embeddings, allow_dangerous_deserialization=True)
    return db

def get_answer(query):
    
    db = load_db()

    
    docs = db.similarity_search(query, k=3)
    
   
    if not docs:
        return {
            "answer": "I don't have enough information to answer that yet. Please upload a PDF.",
            "sources": [],
            "context": ""
        }

    
    context_text = "\n\n".join([doc.page_content for doc in docs])
    
    unique_sources = set()
    for doc in docs:
        source_name = doc.metadata.get("source", "Unknown File")
        
        
        if "/" in source_name:
            source_name = source_name.split("/")[-1]
        elif "\\" in source_name:
            source_name = source_name.split("\\")[-1]

        page_num = doc.metadata.get('page', 0) + 1 
        unique_sources.add(f"{source_name} (Page {page_num})")

    
    llm = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)

    prompt = f"""
    ### ROLE
    You are an expert University Teaching Assistant. Your goal is to help students prepare for exams with accurate, citation-based answers.

    ### STRICT INSTRUCTIONS
    1. Answer the question based *ONLY* on the provided CONTEXT below.
    2. If the answer is not in the context, strictly state: "I cannot find this information in the course materials."
    3. Structure your answer in clear **Bullet Points** if it involves a list or steps.
    4. Be concise but professional.

    ### CONTEXT
    {context_text}

    ### QUESTION
    {query}

    ### ANSWER
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "sources": list(unique_sources),
        "context": context_text
    }

if __name__ == "__main__":
    
    test_question = "What are encoders?"
    result = get_answer(test_question)
    print("\n" + "="*50)
    print(f" AI ANSWER:\n{result['answer']}")
    print("="*50)