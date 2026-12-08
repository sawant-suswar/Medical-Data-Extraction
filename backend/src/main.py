from fastapi import FastAPI,Form,UploadFile,File
from extractor import extractor
import uvicorn
import uuid
import os

app = FastAPI()

@app.post("/post_doc")
def post_doc(
        file_format:str= Form(...),
        file:UploadFile= File(...),
):
    file_path = "../uploads/"+str(uuid.uuid4())+".pdf"
    content = file.file.read()
    with open(file_path,"wb") as f:
        f.write(content)
    try:
        extracted_data = extractor(file_path, file_format)

    except Exception as e:
        extracted_data = {
            'error': str(e)
        }
    if os.path.exists(file_path):
        os.remove(file_path)

    return extracted_data

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)