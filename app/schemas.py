from pydantic import BaseModel, Field

class PredictionInput(BaseModel):
    Age: int
    Attendance: float = Field(..., alias="Attendance (%)")
    Midterm_Score: float
    Final_Score: float
    Assignments_Avg: float
    Quizzes_Avg: float
    Participation_Score: float
    Projects_Score: float
    Study_Hours_per_Week: float
    Stress_Level: int = Field(..., alias="Stress_Level (1-10)")
    Sleep_Hours_per_Night: float
    Gender_Female: int
    Gender_Male: int
    Extracurricular_Activities_No: int
    Extracurricular_Activities_Yes: int
    Internet_Access_at_Home_No: int
    Internet_Access_at_Home_Yes: int
    Parent_Education_Level_Bachelor: int = Field(..., alias="Parent_Education_Level_Bachelor's")
    Parent_Education_Level_High_School: int = Field(..., alias="Parent_Education_Level_High School")
    Parent_Education_Level_Master: int = Field(..., alias="Parent_Education_Level_Master's")
    Parent_Education_Level_PhD: int
    Family_Income_Level_High: int
    Family_Income_Level_Low: int
    Family_Income_Level_Medium: int

    class Config:
        allow_population_by_field_name = True

from datetime import datetime
from typing import List

class PredictionCreate(BaseModel):
    student_name: str
    predicted_grade: str
    input_data: str  # Stored as JSON string

class PredictionOut(BaseModel):
    id: int
    student_name: str
    predicted_grade: str
    input_data: str
    timestamp: datetime

    class Config:
        orm_mode = True

class UserPredictions(BaseModel):
    predictions: List[PredictionOut]

    # This model is used to return a list of predictions for a user


from datetime import datetime

class PredictionOut(BaseModel):
    id: int
    student_name: str
    predicted_grade: str
    input_data: dict
    timestamp: datetime

    class Config:
        orm_mode = True
