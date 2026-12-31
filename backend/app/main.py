
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel

from app.rag import retrieve_documents
from app.llm import extract_parameters
from app.validator import validate_parameters
from app.xml_generator import (
    generate_xml,
    validate_xml
)

app = FastAPI(
    title="SetupPilot API",
    description="AI Engineering Setting File Copilot"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

class AnalyzeRequest(BaseModel):
    requirement: str

class GenerateRequest(BaseModel):
    parameters: dict

@app.get("/")
def home():

    return {
        "message": "SetupPilot API is running"
    }

@app.post("/analyze")
def analyze(request: AnalyzeRequest):

    try:

        # Step 1: Retrieve engineering knowledge
        retrieved_docs = retrieve_documents(
            request.requirement,
            top_k=3
        )

        # Step 2: Extract parameters using LLM
        extracted_data = extract_parameters(
            request.requirement,
            retrieved_docs
        )

        # Step 3: Validate extracted parameters
        validation = validate_parameters(
            extracted_data
        )

        return {
            "status": (
                "ready"
                if validation["valid"]
                else "needs_clarification"
                if validation["missing_fields"]
                else "invalid"
            ),
            "parameters": validation["data"],
            "missing_fields": validation["missing_fields"],
            "errors": validation["errors"],
            "retrieved_documents": [
                {
                    "id": doc["id"],
                    "title": doc["metadata"]["title"],
                    "content": doc["content"]
                }
                for doc in retrieved_docs
            ]
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

@app.post("/generate-xml")
def create_xml(request: GenerateRequest):

    validation = validate_parameters(
        request.parameters
    )

    if not validation["valid"]:

        raise HTTPException(
            status_code=400,
            detail=validation
        )

    xml_content = generate_xml(
        validation["data"]
    )

    xml_check = validate_xml(
        xml_content
    )

    if not xml_check["valid"]:

        raise HTTPException(
            status_code=400,
            detail=xml_check
        )

    return {
        "status": "success",
        "xml": xml_content,
        "validation": xml_check
    }

@app.post("/validate-xml")
def check_xml(request: dict):

    xml_content = request.get("xml", "")

    result = validate_xml(xml_content)

    return result