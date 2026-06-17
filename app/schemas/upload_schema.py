from pydantic import BaseModel


class GenerateUploadURLSchema(BaseModel):
    file_name: str
    content_type: str


class GeneratedUploadURLResponse(BaseModel):
    signed_url: str
    unique_file_name: str
