import azure.functions as func
import logging
import json
import os
from datetime import datetime, timezone
from azure.storage.blob import BlobServiceClient

app = func.FunctionApp()


@app.blob_trigger(
    arg_name="myblob",
    path="incoming/{name}",
    connection="AzureWebJobsStorage"
)
def ProcessUploadedFile(myblob: func.InputStream):
    logging.info(f"Processing uploaded file: {myblob.name}")

    try:
        file_content = myblob.read().decode("utf-8")

        words = file_content.split()
        characters = len(file_content)

        result = {
            "file_name": os.path.basename(myblob.name),
            "blob_path": myblob.name,
            "file_size_bytes": myblob.length,
            "word_count": len(words),
            "character_count": characters,
            "processed_at_utc": datetime.now(timezone.utc).isoformat(),
            "status": "processed"
        }

        connection_string = os.environ["AzureWebJobsStorage"]
        blob_service_client = BlobServiceClient.from_connection_string(connection_string)

        output_container = "processed"
        output_file_name = os.path.basename(myblob.name) + ".json"

        output_blob_client = blob_service_client.get_blob_client(
            container=output_container,
            blob=output_file_name
        )

        output_blob_client.upload_blob(
            json.dumps(result, indent=4),
            overwrite=True
        )

        logging.info(f"Processing complete. Result saved to processed/{output_file_name}")

    except Exception as e:
        logging.error(f"Error processing file: {str(e)}")
        raise