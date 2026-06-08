
from fastapi import APIRouter, UploadFile, File, HTTPException
import tempfile
from pathlib import Path
import fitz  # PyMuPDF
from utils.resume_parser import parse_resume_with_llm
router = APIRouter()


@router.post("/upload_resume")
async def upload_resume(upload_file: UploadFile = File(...)):
    temp_path = None
    try:
        suffix = Path(upload_file.filename).suffix or ".pdf"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            temp_path = temp_file.name
            content = await upload_file.read()
            temp_file.write(content)

            doc = fitz.open(temp_path)

            text = []
            for page in doc:
                page_text = page.get_text("text", sort=True)
                text.append(page_text)
            doc.close()

        full_text = "\n".join(text)
        
        if not full_text.strip():
            raise HTTPException(status_code=400, detail="Uploaded resume is empty or could not be parsed.")
        
        parsed_data = parse_resume_with_llm(full_text)
        return {"parsed_data": parsed_data}
        
        


    except Exception as e:
        print(f"Error uploading file: {e}")
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if temp_path and Path(temp_path).exists():
            Path(temp_path).unlink(missing_ok=True)