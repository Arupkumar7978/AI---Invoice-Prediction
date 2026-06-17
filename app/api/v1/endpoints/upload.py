from fastapi import APIRouter, UploadFile, File

from app.schemas.upload_schema import GenerateUploadURLSchema, GeneratedUploadURLResponse
from app.services.storage.upload_service import generate_presigned_url, upload_to_storage

router = APIRouter(prefix="/upload", tags=["upload"])


@router.post("/generate-url", response_model=GeneratedUploadURLResponse)
async def generate_url(payload: GenerateUploadURLSchema):
    return await generate_presigned_url(**payload.model_dump())


@router.post("/")
async def upload_file(file: UploadFile = File(...)):
    return await upload_to_storage(file)
