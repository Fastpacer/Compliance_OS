from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
import shutil

from app.rag.index_document import DocumentIndexer

from app.agents.compliance_agent import ComplianceAgent
from app.agents.retrieval_agent import RetrievalAgent
from app.agents.risk_agent import RiskAgent
from app.agents.report_agent import ReportAgent

from app.workflow.compliance_workflow import compliance_workflow


router = APIRouter()


class QueryRequest(BaseModel):
    query: str


@router.get("/")
def root():

    return {
        "message": "ComplianceOS API running"
    }


@router.post("/upload")
def upload_document(
    file: UploadFile = File(...)
):

    indexer = DocumentIndexer()

    file_path = f"data/raw/{file.filename}"

    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    indexer.index_pdf(file_path)

    return {
        "message": f"{file.filename} uploaded and indexed successfully."
    }


@router.post("/query")
def query_documents(
    request: QueryRequest
):

    initial_state = {
        "query": request.query,
        "retrieved_chunks": [],
        "compliance_analysis": "",
        "risk_assessment": "",
        "final_report": {}
    }

    result = compliance_workflow.invoke(
        initial_state
    )

    return result["final_report"]