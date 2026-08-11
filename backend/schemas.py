from typing import Literal
from pydantic import BaseModel, Field, field_validator

class PredictRequest(BaseModel):
    hours_studied: float = Field(
        ...,
        ge=1.0,
        le=10.0,
        description="Daily hours spent studying (1.0 to 10.0)",
        examples=[7.0]
    )
    previous_scores: float = Field(
        ...,
        ge=0.0,
        le=100.0,
        description="Previous exam score percentage (0.0 to 100.0)",
        examples=[85.0]
    )
    extracurricular_activities: Literal["Yes", "No"] = Field(
        ...,
        description="Participation in extracurricular activities ('Yes' or 'No')",
        examples=["Yes"]
    )
    sleep_hours: float = Field(
        ...,
        ge=1.0,
        le=12.0,
        description="Daily sleep hours (1.0 to 12.0)",
        examples=[7.0]
    )
    sample_question_papers_practiced: int = Field(
        ...,
        ge=0,
        le=50,
        description="Number of practice question papers completed (0 to 50)",
        examples=[5]
    )

    def to_dataframe(self):
        import pandas as pd
        data = {
            'Hours Studied': [self.hours_studied],
            'Previous Scores': [self.previous_scores],
            'Extracurricular Activities': [self.extracurricular_activities],
            'Sleep Hours': [self.sleep_hours],
            'Sample Question Papers Practiced': [self.sample_question_papers_practiced]
        }
        return pd.DataFrame(data)


class PredictResponse(BaseModel):
    predicted_marks: float = Field(..., description="Predicted Performance Index / Marks (0 to 100)")
    status: str = Field(default="success", description="Prediction response status")
    message: str = Field(default="Prediction generated successfully", description="Informational message")


class HealthResponse(BaseModel):
    status: str = Field(..., description="Service status ('healthy')")
    model_loaded: bool = Field(..., description="Whether the ML model pipeline is loaded")
