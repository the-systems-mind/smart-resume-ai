from fastapi import FastAPI 
from app.api.routes import resume 

app = FastAPI(title="AI Resume Analyzer") 

app.include_router(resume.router) 