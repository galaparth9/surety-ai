from google.adk.tools import tool
import re


@tool
def sanitize_chunks(data: dict):
    chunks = data["chunks"]
    sanitized_chunks = []

    for chunk in chunks:
        text = chunk

        # Remove policy numbers (long numbers)
        text = re.sub(r'\b\d{6,}\b', '[REDACTED_NUMBER]', text)

        # Remove names (basic pattern)
        text = re.sub(r'[A-Z][a-z]+ [A-Z][a-z]+', '[REDACTED_NAME]', text)

        # Remove emails
        text = re.sub(r'\S+@\S+', '[REDACTED_EMAIL]', text)

        # Remove phone numbers
        text = re.sub(r'\b\d{10}\b', '[REDACTED_PHONE]', text)

        sanitized_chunks.append(text)

    return {
        **data,
        "chunks": sanitized_chunks
    }
