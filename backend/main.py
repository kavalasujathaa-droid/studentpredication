from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from backend.schemas import PredictRequest, PredictResponse, HealthResponse
from backend.model_service import model_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: load ML model once
    try:
        model_service.load_model()
    except Exception as e:
        print(f"[ERROR] Failed to load model at startup: {e}")
    yield
    # Shutdown logic if any
    print("[INFO] Shutting down Student Marks Prediction API...")

app = FastAPI(
    title="Student Marks Prediction API",
    description="Supervised Regression API predicting student exam marks based on academic and behavioral features.",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for local development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health", response_model=HealthResponse, tags=["Health"])
def health_check():
    return HealthResponse(
        status="healthy",
        model_loaded=model_service.is_loaded
    )

@app.post("/predict", response_model=PredictResponse, tags=["Inference"])
def predict_marks(request: PredictRequest):
    if not model_service.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model is not loaded on server."
        )
    
    try:
        predicted_score = model_service.predict(request)
        return PredictResponse(
            predicted_marks=predicted_score,
            status="success",
            message="Prediction generated successfully"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Inference error: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
