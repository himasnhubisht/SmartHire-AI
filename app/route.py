from fastapi import APIRouter, File, UploadFile, HTTPException

from app.schema import question

from app.services.pdf_service import extract_and_chunk
from app.services.vector_service import save_to_vector_db
from app.services.retrival_service import search_candidates

router = APIRouter()


@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are accepted"
        )

    contents = await file.read()

    path = f"uploads/{file.filename}"

    with open(path, "wb") as f:
        f.write(contents)

    documents = extract_and_chunk(
        path,
        file.filename
    )

    save_to_vector_db(documents)

    return {
        "message": "Resume uploaded successfully",
        "filename": file.filename
    }


@router.post("/query")
async def query(question: question):

    response = search_candidates(
        question.question
    )

    return response