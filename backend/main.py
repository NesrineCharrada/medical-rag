from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil
import os
from pathlib import Path

from ocr_service import extract_text_from_image
from llm_service import summarize_medical_text, generate_response
from simple_rag_service import RAGService

app = FastAPI(title="Medical Test Analyzer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

rag = RAGService()
current_context = {"text": "", "summary": ""}
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

class ChatRequest(BaseModel):
    question: str
    history: list = []

@app.get("/")
def root():
    return {"message": "Medical Test Analyzer API", "status": "running"}

@app.post("/upload")
async def upload_and_process(file: UploadFile = File(...)):
    allowed_types = ["image/jpeg", "image/png", "image/jpg", "image/webp"]
    if file.content_type not in allowed_types:
        raise HTTPException(400, "File must be an image")
    
    file_path = UPLOAD_DIR / file.filename
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    
    try:
        extracted_text = extract_text_from_image(str(file_path))
        if not extracted_text.strip():
            raise HTTPException(400, "Could not extract text")
        
        doc_id = rag.add_document(extracted_text, {"filename": file.filename})
        summary = summarize_medical_text(extracted_text)
        
        current_context["text"] = extracted_text
        current_context["summary"] = summary
        
        return {"success": True, "extracted_text": extracted_text, "summary": summary, "document_id": doc_id}
    finally:
        if file_path.exists():
            os.remove(file_path)

@app.post("/chat")
async def chat_with_document(request: ChatRequest):
    if not current_context["text"]:
        raise HTTPException(400, "No document uploaded")
    
    relevant_chunks = rag.query(request.question, n_results=3)
    context = "\n\n".join(relevant_chunks)
    
    response = generate_response(
        question=request.question,
        context=context,
        summary=current_context["summary"],
        history=request.history
    )
    return {"answer": response, "sources": relevant_chunks[:2]}

@app.post("/clear")
async def clear_context():
    current_context["text"] = ""
    current_context["summary"] = ""
    rag.clear()
    return {"success": True}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
