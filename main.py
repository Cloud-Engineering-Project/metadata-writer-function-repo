import base64
import json
from datetime import datetime, timezone

from google.cloud import firestore

db = firestore.Client()


def metadata_writer(event, context):
    message_data = base64.b64decode(event["data"]).decode("utf-8")
    payload = json.loads(message_data)

    email = payload["email"]
    bucket = payload["bucket"]
    object_name = payload["object"]
    output_filename = payload["output_filename"]
    output_type = payload["output_type"]

    file_url = f"gs://{bucket}/{object_name}"

    db.collection("converted_files").add({
        "email": email,
        "file_url": file_url,
        "output_filename": output_filename,
        "output_type": output_type,
        "created_at": datetime.now(timezone.utc),
    })