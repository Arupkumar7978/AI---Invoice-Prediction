import boto3

from app.core.config import settings

r2_client = boto3.client(
    service_name='s3',
    endpoint_url=settings.CLOUD_STORAGE_ENDPOINT_URL.replace("<accountid>", settings.CLOUD_STORAGE_ACCOUNT_ID),
    aws_access_key_id=settings.CLOUD_STORAGE_ACCESS_KEY_ID,
    aws_secret_access_key=settings.CLOUD_STORAGE_SECRET_ACCESS_KEY,
    region_name=settings.CLOUD_STORAGE_REGION,
)
