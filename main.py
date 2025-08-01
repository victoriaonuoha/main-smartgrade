from fastapi import FastAPI
from app import auth  # Import the auth router
from database.db import Base, engine

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# cors middleware
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import auth  # Import the auth router
from app import predict
from database.db import Base, engine

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Configure CORS origins allowed to call your backend
origins = [
    "http://localhost:3000",  # your frontend development URL (change if different)
    "http://localhost:8080",  # your frontend development URL (change if different)
    "https://your-frontend-domain.com",  # production frontend domain
    # Add other origins if needed
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,           # allowed origins
    allow_credentials=True,          # allow cookies, authorization headers
    allow_methods=["*"],             # allow all methods (GET, POST, etc.)
    allow_headers=["*"],             # allow all headers
)

# Include the auth and predict routers
app.include_router(auth.router)
app.include_router(predict.router)

# Include the auth routes
app.include_router(auth.router)

from app import predict
app.include_router(predict.router)
