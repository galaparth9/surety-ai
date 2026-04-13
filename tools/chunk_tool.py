from google.adk.tools import tool


@tool
def chunk_text(data: dict, size: int = 500, overlap: int = 100):
    text = data["text"]

    chunks = []
    start = 0

    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start += size - overlap

    return {**data, "chunks": chunks}
