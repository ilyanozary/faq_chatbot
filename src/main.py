from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import List, Dict, Optional, Any
import os
from pathlib import Path
from dotenv import load_dotenv

# Import RAG module
from rag import get_faq_retriever

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="FAQ Chatbot API",
    description="A RAG-based FAQ chatbot for customer support",
    version="1.0.0"
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
static_dir = Path(__file__).parent / "static"
static_dir.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=static_dir), name="static")

templates = Jinja2Templates(directory=str(static_dir))

# Models
class ChatMessage(BaseModel):
    question: str
    chat_history: Optional[List[Dict[str, str]]] = []

class ChatResponse(BaseModel):
    answer: str
    source_documents: List[Dict[str, Any]] = []
    error: Optional[str] = None

# Initialize RAG retriever
knowledge_base_path = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), 
    "data", 
    "faqs.json"
)

# Add error handling for missing knowledge base
if not os.path.exists(knowledge_base_path):
    raise FileNotFoundError(f"Knowledge base not found at {knowledge_base_path}")

# Initialize the retriever
try:
    faq_retriever = get_faq_retriever(knowledge_base_path)
except Exception as e:
    raise RuntimeError(f"Failed to initialize FAQ retriever: {str(e)}")

# Routes
@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    """Serve the main chat interface."""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/chat-ui", response_class=HTMLResponse)
async def chat_ui(request: Request):
    """Alternative route to the chat UI."""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "faq-chatbot"}

@app.post("/api/chat", response_model=ChatResponse)
async def chat(chat_message: ChatMessage):
    """
    Main chat endpoint that processes user questions and returns responses
    using the RAG pipeline.
    """
    try:
        if not chat_message.question.strip():
            return ChatResponse(
                answer="Please provide a valid question.",
                source_documents=[]
            )
        
        # Get answer from RAG system
        response = faq_retriever.get_answer(chat_message.question)
        return response
        
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "answer": "An error occurred while processing your request.",
                "error": str(e),
                "source_documents": []
            }
        )

# Error handlers
@app.exception_handler(404)
async def not_found_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=404,
        content={"message": "The requested resource was not found"}
    )

@app.exception_handler(500)
async def server_error_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"message": "Internal server error"}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
