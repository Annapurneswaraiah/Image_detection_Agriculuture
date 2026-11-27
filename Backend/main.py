
from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from starlette.concurrency import run_in_threadpool
from PIL import Image, UnidentifiedImageError
from io import BytesIO

from Backend.detector import load_model, detect_objects


app = FastAPI(
    title="AgriAI YOLO Image Detection API",
    description="Animal and object detection using YOLO",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def home():
    return {
        "message": "AgriAI Image Detection API",
        "status": "Running"
    }


@app.get("/health")
def health():
    try:
        load_model()
        return {
            "status": "healthy",
            "model_loaded": True
        }
    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )


# YOLO IMAGE DETECTION
@app.post("/api/v1/detection/predict")
async def image_detection(
    img: UploadFile = File(...),
    confidence: float = Query(0.25, ge=0, le=1)
):

    # Validate image format
    if img.content_type not in [
        "image/jpeg",
        "image/png",
        "image/webp"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Upload JPG, PNG or WEBP images only"
        )

    contents = await img.read()

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Please upload an image"
        )

    if len(contents) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Maximum image size is 10 MB"
        )

    try:
        image = Image.open(BytesIO(contents))
        image.load()
        image = image.convert("RGB")

    except (UnidentifiedImageError, OSError):
        raise HTTPException(
            status_code=400,
            detail="Invalid image file"
        )

    try:
        result = await run_in_threadpool(
            detect_objects,
            image,
            confidence
        )

        return {
            "success": True,
            "filename": img.filename,
            **result
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Detection failed: {str(error)}"
        )

    finally:
        await img.close()
