from uuid import uuid4

from fastapi import UploadFile

from app.core.config import settings
from app.services.storage.r2_client import r2_client


async def upload_to_storage(file: UploadFile):
    file_extension = file.filename.split('.')[-1]

    file_name = f"invoices/{uuid4()}.{file_extension}"

    r2_client.upload_fileobj(
        Fileobj=file.file,
        Bucket=settings.CLOUD_STORAGE_BUCKET_NAME,
        Key=file_name,
        ExtraArgs={
            "ContentType": file.content_type,
        }
    )

    return {
        "file_name": file_name
    }


async def generate_presigned_url(file_name: str, content_type: str):
    extension = file_name.split('.')[-1]
    unique_file_name = f"invoices-{uuid4()}.{extension}"

    signed_url = r2_client.generate_presigned_url(
        ClientMethod="put_object",
        Params={
            "Bucket": settings.CLOUD_STORAGE_BUCKET_NAME,
            "Key": unique_file_name,
            "ContentType": content_type
        },
        ExpiresIn=300
    )
    return {
        "signed_url": signed_url,
        "unique_file_name": unique_file_name
    }
