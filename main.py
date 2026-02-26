from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid

from crewai import Crew, Process
from task import analyze_financial_document
from agents import financial_analyst

from database import SessionLocal, engine
from models import AnalysisResult
from database import Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Financial Document Analyzer")


def run_crew(query: str, file_path: str):
    crew = Crew(
        agents=[financial_analyst],
        tasks=[analyze_financial_document],
        process=Process.sequential
    )

    return crew.kickoff({
        "query": query,
        "path": file_path
    })


@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}


@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    query: str = Form("Analyze this financial document for investment insights")
):
    os.makedirs("data", exist_ok=True)
    file_id = str(uuid.uuid4())
    file_path = f"data/{file_id}.pdf"

    db = SessionLocal()

    try:
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)

        result = run_crew(query.strip(), file_path)

        # Save to DB
        record = AnalysisResult(
            filename=file.filename,
            query=query,
            analysis=str(result)
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        return {
            "status": "success",
            "analysis_id": record.id,
            "filename": file.filename,
            "analysis": str(result)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        db.close()
        if os.path.exists(file_path):
            os.remove(file_path)