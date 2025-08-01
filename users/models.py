from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database.db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)  # ← NEW
    email    = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)

    predictions = relationship("Prediction", back_populates="owner")


class Prediction(Base):
    __tablename__ = "predictions"

    id              = Column(Integer, primary_key=True, index=True)
    student_name    = Column(String)
    predicted_grade = Column(String)
    input_data      = Column(String)                 # raw JSON
    timestamp       = Column(DateTime, default=datetime.utcnow)

    user_id = Column(Integer, ForeignKey("users.id"))
    owner   = relationship("User", back_populates="predictions")
