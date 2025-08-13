from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import uvicorn

from config import Config
from copywriter import Copywriter
from vector_store import VectorStore
from brand_style import BrandStyleManager

# Initialize FastAPI app
app = FastAPI(
    title=Config.API_TITLE,
    version=Config.API_VERSION,
    description=Config.API_DESCRIPTION
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
copywriter = Copywriter()
vector_store = VectorStore()
brand_style = BrandStyleManager()

# Pydantic models for request/response
class CopyRequest(BaseModel):
    prompt: str
    content_type: str = "general"
    additional_context: Optional[Dict[str, Any]] = None

class CopyResponse(BaseModel):
    copy: str
    content_type: str
    validation: Dict[str, Any]
    relevant_content_used: int
    generation_id: str
    timestamp: str

class TrainingDataRequest(BaseModel):
    documents: List[Dict[str, Any]]

class BrandGuidelineRequest(BaseModel):
    guideline_type: str
    data: Any

class SearchRequest(BaseModel):
    query: str
    top_k: int = 5

@app.on_event("startup")
async def startup_event():
    """Initialize the application on startup"""
    try:
        Config.validate_config()
        print("✅ Configuration validated successfully")
        print("✅ Marketing Assistant AI is ready!")
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        raise e

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Marketing Assistant AI API",
        "version": Config.API_VERSION,
        "status": "running"
    }

@app.post("/generate-copy", response_model=CopyResponse)
async def generate_copy(request: CopyRequest):
    """
    Generate marketing copy based on the provided prompt
    
    Args:
        request: CopyRequest containing prompt and optional parameters
        
    Returns:
        CopyResponse with generated copy and metadata
    """
    try:
        result = copywriter.generate_copy(
            prompt=request.prompt,
            content_type=request.content_type,
            additional_context=request.additional_context
        )
        
        if 'error' in result:
            raise HTTPException(status_code=500, detail=result['error'])
        
        return CopyResponse(**result)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        stats = copywriter.get_system_stats()
        return {
            "status": "healthy",
            "system_stats": stats
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Health check failed: {str(e)}")

@app.post("/add-training-data")
async def add_training_data(request: TrainingDataRequest):
    """
    Add training data to the vector store
    
    Args:
        request: TrainingDataRequest containing documents to add
    """
    try:
        copywriter.add_training_data(request.documents)
        return {"message": f"Successfully added {len(request.documents)} documents"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/search")
async def search_content(request: SearchRequest):
    """
    Search for relevant content in the vector store
    
    Args:
        request: SearchRequest containing query and top_k parameter
    """
    try:
        if not Config.get_use_embeddings():
            return {
                "query": request.query,
                "results": [],
                "total_found": 0,
                "message": "Search disabled - embeddings not available"
            }
        
        results = vector_store.search(request.query, request.top_k)
        return {
            "query": request.query,
            "results": results,
            "total_found": len(results)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/update-brand-guidelines")
async def update_brand_guidelines(request: BrandGuidelineRequest):
    """
    Update brand style guidelines
    
    Args:
        request: BrandGuidelineRequest containing guideline type and data
    """
    try:
        copywriter.update_brand_guidelines(request.guideline_type, request.data)
        return {"message": f"Successfully updated {request.guideline_type} guidelines"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/brand-guidelines")
async def get_brand_guidelines():
    """Get current brand style guidelines"""
    try:
        return brand_style.get_style_summary()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/generation-history")
async def get_generation_history(limit: int = 10):
    """
    Get recent generation history
    
    Args:
        limit: Number of recent generations to return
    """
    try:
        history = copywriter.get_generation_history(limit)
        return {
            "history": history,
            "total_returned": len(history)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/system-stats")
async def get_system_stats():
    """Get comprehensive system statistics"""
    try:
        return copywriter.get_system_stats()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/documents/{document_id}")
async def delete_document(document_id: str):
    """
    Delete a document from the vector store
    
    Args:
        document_id: ID of the document to delete
    """
    try:
        if not Config.get_use_embeddings():
            return {"message": "Vector store disabled - embeddings not available"}
        
        vector_store.delete_document(document_id)
        return {"message": f"Successfully deleted document {document_id}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/documents")
async def get_all_documents():
    """Get all documents in the vector store"""
    try:
        if not Config.get_use_embeddings():
            return {
                "documents": [],
                "total_documents": 0,
                "message": "Vector store disabled - embeddings not available"
            }
        
        documents = vector_store.get_all_documents()
        return {
            "documents": documents,
            "total_documents": len(documents)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 