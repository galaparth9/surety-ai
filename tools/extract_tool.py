from google.adk.tools import tool
import pdfplumber


@tool
def extract_text(data: dict):
    file_path = data["file_path"]

    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return {**data, "text": text}
