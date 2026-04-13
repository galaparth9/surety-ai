from google.adk.tools import tool
import re


@tool
def sanitize_chunks(chunks: list):
    sanitized = []

    for c in chunks:
        text = c["text"]
        text = re.sub(r'\b\d{6,}\b', '[REDACTED]', text)
        sanitized.append({**c, "text": text})

    return sanitized
