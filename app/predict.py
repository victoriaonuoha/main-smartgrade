from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies import get_current_user
from app.schemas import PredictionInput
from database.db import get_db
from users.models import User, Prediction

import pandas as pd
import joblib
import json

router = APIRouter()

# Load model and label encoder
model = joblib.load("model/student_performance_model.pkl")
label_encoder = joblib.load("model/label_encoder.pkl")


@router.post("/predict")
def make_prediction(
    input_data: PredictionInput,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Convert input to DataFrame
    input_dict = input_data.dict(by_alias=True)
    input_df = pd.DataFrame([input_dict])

    # Predict using model
    prediction = model.predict(input_df)
    predicted_label = label_encoder.inverse_transform(prediction)[0]

    # Save prediction
    new_prediction = Prediction(
        student_name=current_user.username,
        predicted_grade=predicted_label,
        input_data=json.dumps(input_dict),  # safer than str()
        user_id=current_user.id
    )
    db.add(new_prediction)
    db.commit()

    return {
        "user": current_user.username,
        "prediction": predicted_label
    }


from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.dependencies import get_current_user
from database.db import get_db
from users.models import Prediction, User
import json



@router.get("/history")
def get_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        predictions = (
            db.query(Prediction)
            .filter(Prediction.user_id == current_user.id)
            .order_by(Prediction.timestamp.desc())
            .all()
        )

        results = []
        for p in predictions:
            try:
                input_data = json.loads(p.input_data)
            except json.JSONDecodeError:
                input_data = {"error": "Invalid input format"}

            results.append({
                "student_name": p.student_name,
                "predicted_grade": p.predicted_grade,
                "input_data": input_data,
                "timestamp": p.timestamp
            })

        return results

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Server error: {str(e)}")

