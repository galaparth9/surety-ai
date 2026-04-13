from agents.upload_agent import upload_agent


def process_upload(file_path: str):
    result = upload_agent.run({
        "file_path": file_path
    })

    return result
