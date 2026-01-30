from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
import uvicorn
import shutil
import os
from rag_engine import get_answer
from ingest import create_vector_db

app = FastAPI(title="AI Research Assistant API")


class QueryRequest(BaseModel):
    query: str

@app.get("/")
def home():
    return {"message": "AI Research Assistant Online."}


@app.get("/files")
def list_files():
    """Returns a list of PDFs sorted by Upload Time (Newest First)."""
    try:
        if not os.path.exists("data"):
            return {"files": []}
        
       
        files = [os.path.join("data", f) for f in os.listdir("data") if f.endswith('.pdf')]
        
        files.sort(key=os.path.getmtime, reverse=True)
        
    
        clean_names = [os.path.basename(f) for f in files]
        
        return {"files": clean_names}
    except Exception as e:
        return {"error": str(e)}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        os.makedirs("data", exist_ok=True)
        file_location = f"data/{file.filename}"
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        
        success = create_vector_db()

        if success:
            return {"message": "Knowledge Base Updated."}
        else:
            raise HTTPException(status_code=500, detail="Failed to ingest.")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ask")
def ask_question(request: QueryRequest):
    user_query = request.query
    if not user_query:
        raise HTTPException(status_code=400, detail="Query cannot be empty.")
    
    try:
        response_data = get_answer(user_query)
        return response_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    uvicorn.run(app, host="127.0.0.1", port=8000)