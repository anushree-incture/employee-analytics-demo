
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from .database import Base, engine, SessionLocal
from .seed import seed_database
from .routes import employees, analytics

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield

app = FastAPI(
    title="Employee Analytics Demo API",
    description="Local employee analytics API for CherryBot assessment.",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(employees.router)
app.include_router(analytics.router)

@app.get("/", tags=["Health"])
def root():
    return {
        "application": "Employee Analytics Demo API",
        "status": "running",
        "docs": "/docs",
        "health": "/health"
    }

@app.get("/health", tags=["Health"])
def health():
    return {"status": "healthy"}
