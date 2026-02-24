from fastapi import FastAPI, UploadFile, File, HTTPException
import time
import os

from services.ocr_service import extract_text
from services.paraphrase_service import paraphrase_text
from handler.file_handler import validate_file, save_file

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Text Simplifier API Running"}

@app.post("/api/process")
async def process_image(image: UploadFile = File(...)):

    start_time = time.time()

    try:
        # validate file
        validate_file(image)

        # save file
        file_path = save_file(image)

        # OCR
        original_text = extract_text(file_path)

        # Paraphrase
        paraphrased_text = paraphrase_text(original_text)

        # remove file after processing
        os.remove(file_path)

        return {
            "success": True,
            "original_text": original_text,
            "paraphrased_text": paraphrased_text,
            "processing_time": f"{round(time.time()-start_time,2)}s"
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))