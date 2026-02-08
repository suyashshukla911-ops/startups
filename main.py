from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routers import users, startup, tasks, protected

from fastapi import FastAPI
from backend.database import Base, engine
from backend import models
from backend.routers import users, startup, tasks

app = FastAPI()

# 🔥 THIS CREATES TABLES
Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(startup.router)
app.include_router(tasks.router)


# CORS FIX (THIS SOLVES EVERYTHING)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(users.router)
app.include_router(startup.router)
app.include_router(tasks.router)
app.include_router(protected.router)

@app.get("/")
def root():
    return {"message": "StartupOps API running"}
