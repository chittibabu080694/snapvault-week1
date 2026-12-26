import json
import os
import uuid
import boto3

REGION = os.environ.get("AWS_REGION", "ap-south-1")
BUCKET = os.environ["UPLOAD_BUCKET"]

s3 = boto3.client("s3", region_name=REGION)

def lambda_handler(event, context):
    body = json.loads(event.get("body", "{}")) if isinstance(event.get("body"), str) else event
    filename = body.get("fileName", "photo.jpg")
    content_type = body.get("fileType", "image/jpeg")

    ext = filename.split(".")[-1] if "." in filename else "jpg"
    key = f"uploads/{uuid.uuid4()}.{ext}"

    url = s3.generate_presigned_url(
        ClientMethod="put_object",
        Params={
            "Bucket": BUCKET,
            "Key": key,
            "ContentType": content_type,
        },
        ExpiresIn=300,  # 5 minutes
    )

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"uploadUrl": url, "key": key}),
    }
