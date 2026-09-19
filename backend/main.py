from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

# Import database engine and Base from your database setup module
from database import engine, Base
# Import model classes so SQLAlchemy discovers them before creating tables
import models 

@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- STARTUP LOGIC ---
    try:
        # 1. Test database connection
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))
        print("\n==============================================")
        print(" SUCCESS: Connected to MySQL database!")
        print("==============================================\n")
        
        # 2. Automatically create database tables if they don't exist
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        print(" Database tables verified / created successfully.")

    except Exception as e:
        print("\n==============================================")
        print(" ERROR: Failed to connect to MySQL database!")
        print(f" Details: {e}")
        print("==============================================\n")
    
    yield  # The FastAPI application serves requests while yield is active
    
    # --- SHUTDOWN LOGIC ---
    await engine.dispose()
    print("Database connection pool closed.")

# Initialize FastAPI with the lifespan handler
app = FastAPI(
    title="PaperTrack API",
    description="Backend API for managing and verifying academic documents.",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production to restrict to specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health Check Route
@app.get("/", tags=["Health"])
async def root():
    return {"status": "online", "message": "PaperTrack API is running successfully!"}