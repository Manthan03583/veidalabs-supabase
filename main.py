from fastapi import FastAPI, HTTPException
from database import supabase
from schema import QueryRequest, JijiResponse

app = FastAPI(title="Learn with Jiji Backend")

@app.post("/ask-jiji", response_model=JijiResponse)
async def ask_jiji(request: QueryRequest):
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    try:
        resource_query = supabase.table("resources").select("*").ilike("title", f"%{request.query}%").execute()
        
        mock_answer = f"Retrieval-Augmented Generation (RAG) for '{request.query}' involves fetching data to enhance LLM accuracy."
        
        return {
            "answer": mock_answer,
            "resources": resource_query.data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal Server Error")