from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
from database import engine
from routes import router

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Fish Freshness AI Backend")

# ==========================================
# CORS CONFIGURATION
# ==========================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace "*" with your frontend's domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include your API routes
app.include_router(router)

@app.get("/")
def root():
    return {"message": "Fish Freshness Scanner API is online. Visit /docs for Swagger UI."}