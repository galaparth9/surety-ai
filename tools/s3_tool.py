from google.adk.tools import tool


@tool
def get_document_url(chunks: list):
    if chunks:
        return chunks[0]["s3_url"]
    return None
