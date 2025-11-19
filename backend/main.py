from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import pytesseract
from PIL import Image
import io
import os
from dotenv import load_dotenv
from typing import Optional
import json
from pydantic import BaseModel

from services.ocr_service import OCRService
from services.llm_service import LLMService
from services.document_processor import DocumentProcessor

load_dotenv()

app = FastAPI(title="Leitor Inteligente de Documentos", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar serviços
ocr_service = OCRService()
llm_service = LLMService()
document_processor = DocumentProcessor(ocr_service, llm_service)


class ProcessResponse(BaseModel):
    success: bool
    text: str
    structured_data: dict
    document_type: str
    summary: Optional[str] = None


@app.get("/")
async def root():
    return {
        "message": "Leitor Inteligente de Notas Fiscais e Boletos API",
        "version": "1.0.0"
    }


@app.get("/health")
async def health():
    """Health check básico"""
    return {"status": "healthy"}


@app.get("/api/health/detailed")
async def health_detailed():
    """Health check detalhado incluindo Ollama e Tesseract"""
    health_status = {
        "status": "healthy",
        "services": {}
    }
    
    # Verificar Tesseract
    try:
        import pytesseract
        version = pytesseract.get_tesseract_version()
        health_status["services"]["tesseract"] = {
            "status": "ok",
            "version": str(version)
        }
    except Exception as e:
        health_status["services"]["tesseract"] = {
            "status": "error",
            "error": str(e)
        }
        health_status["status"] = "degraded"
    
    # Verificar Ollama
    try:
        import httpx
        ollama_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        llm_provider = os.getenv("LLM_PROVIDER", "ollama")
        
        if llm_provider == "ollama":
            async with httpx.AsyncClient(timeout=5.0) as client:
                response = await client.get(f"{ollama_url}/api/tags")
                if response.status_code == 200:
                    health_status["services"]["ollama"] = {
                        "status": "ok",
                        "url": ollama_url
                    }
                else:
                    health_status["services"]["ollama"] = {
                        "status": "error",
                        "error": f"Status {response.status_code}"
                    }
                    health_status["status"] = "degraded"
        else:
            health_status["services"]["ollama"] = {
                "status": "not_configured",
                "provider": llm_provider
            }
    except httpx.ConnectError:
        health_status["services"]["ollama"] = {
            "status": "error",
            "error": "Não foi possível conectar ao servidor Ollama",
            "suggestion": "Execute 'ollama serve' ou 'python check_ollama.py'"
        }
        health_status["status"] = "degraded"
    except Exception as e:
        health_status["services"]["ollama"] = {
            "status": "error",
            "error": str(e)
        }
        health_status["status"] = "degraded"
    
    return health_status


@app.post("/api/process", response_model=ProcessResponse)
async def process_document(file: UploadFile = File(...)):
    """
    Processa um documento (nota fiscal ou boleto) usando OCR + LLM
    """
    try:
        # Validar tipo de arquivo
        if not file.content_type or not file.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail="Apenas arquivos de imagem são suportados (PNG, JPG, JPEG)"
            )
        
        # Ler arquivo
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        # Processar documento
        result = await document_processor.process(image, file.filename)
        
        return ProcessResponse(
            success=True,
            text=result["text"],
            structured_data=result["structured_data"],
            document_type=result["document_type"],
            summary=result.get("summary")
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao processar documento: {str(e)}")


@app.post("/api/process-batch")
async def process_batch(files: list[UploadFile] = File(...)):
    """
    Processa múltiplos documentos de uma vez
    """
    results = []
    
    for file in files:
        try:
            contents = await file.read()
            image = Image.open(io.BytesIO(contents))
            result = await document_processor.process(image, file.filename)
            results.append({
                "filename": file.filename,
                "success": True,
                **result
            })
        except Exception as e:
            results.append({
                "filename": file.filename,
                "success": False,
                "error": str(e)
            })
    
    return {"results": results}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

