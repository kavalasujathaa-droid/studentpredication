import os
import joblib
import pandas as pd
from backend.schemas import PredictRequest

class ModelService:
    def __init__(self, model_path: str = "models/student_marks_model.joblib"):
        self.model_path = model_path
        self.model = None

    def load_model(self):
        if not os.path.exists(self.model_path):
            # Fallback path if run from inside backend folder
            alt_path = os.path.join("..", self.model_path)
            if os.path.exists(alt_path):
                self.model_path = alt_path
            else:
                raise FileNotFoundError(f"Model file not found at {self.model_path} or {alt_path}")
        
        self.model = joblib.load(self.model_path)
        print(f"[ModelService] Loaded model successfully from {self.model_path}")

    @property
    def is_loaded(self) -> bool:
        return self.model is not None

    def predict(self, request: PredictRequest) -> float:
        if not self.is_loaded:
            raise RuntimeError("Model is not loaded. Call load_model() first.")
        
        input_df = request.to_dataframe()
        prediction = self.model.predict(input_df)[0]
        
        # Clip to valid marks range 0.0 - 100.0
        clipped_prediction = max(0.0, min(100.0, float(prediction)))
        return round(clipped_prediction, 2)


# Singleton instance
model_service = ModelService()
