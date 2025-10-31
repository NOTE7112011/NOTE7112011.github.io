from fastapi import APIRouter, UploadFile, File, HTTPException
from PIL import Image
import pytesseract
from io import BytesIO
import base64

router = APIRouter()

@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    contents = await file.read()
    try:
        img = Image.open(BytesIO(contents))
    except Exception as e:
        raise HTTPException(status_code=400, detail="Invalid image")
    text = pytesseract.image_to_string(img, lang="eng+vie")
    # naive parse: return full OCR text and basic tokens
    return {"ocr_text": text}