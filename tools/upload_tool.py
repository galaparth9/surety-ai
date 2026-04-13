from google.adk.tools import tool
import boto3
import os
import uuid

s3 = boto3.client(
    "s3",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY"),
    aws_secret_access_key=os.getenv("AWS_SECRET_KEY"),
)

BUCKET = os.getenv("S3_BUCKET")


@tool
def upload_to_s3(file_path: str):
    policy_id = str(uuid.uuid4())
    key = f"{policy_id}.pdf"

    with open(file_path, "rb") as f:
        s3.upload_fileobj(f, BUCKET, key)

    url = f"https://{BUCKET}.s3.amazonaws.com/{key}"

    return {
        "policy_id": policy_id,
        "s3_url": url,
        "file_path": file_path
    }
