from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.auth import router as auth_router 
app = FastAPI(title="AI Email Assistant API")

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://your-app.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router) 

@app.get("/")
def read_root():
    return {"message": "AI Email Assistant API is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

