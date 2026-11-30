
from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from starlette.concurrency import run_in_threadpool
from PIL import Image, UnidentifiedImageError
from io import BytesIO

from Backend.detector import load_model, detect_objects


# Initialize FastAPI
app = FastAPI(
    title="AgriAI YOLO Image Detection API",
    description="Animal and object detection using YOLO",
    version="1.0.0"
)

origins = [
    "https://ais-dev-lrnrtuem5gbgnhccgy4xdz-87193955507.asia-southeast1.run.app",
]

# # CORS Configuration
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=False,
#     allow_methods=["*"],
#     allow_headers=["*"]
# )


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=[
        "Authorization",
        "Content-Type",
        "Accept",
    ],
)


# Home Endpoint
@app.get("/")
def home():
    return {
        "message": "AgriAI Image Detection API",
        "status": "Running"
    }


# Health Check Endpoint
@app.get("/health")
@app.get("/api/v1/health")
def health_check():
    try:
        load_model()

        return {
            "status": "healthy",
            "model_loaded": True,
            "message": "YOLO model is ready"
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Model loading failed: {str(error)}"
        )


# YOLO Image Detection Endpoint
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

    # Read uploaded image
    contents = await img.read()

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Please upload an image"
        )

    # Validate image size
    if len(contents) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Maximum image size is 10 MB"
        )

    # Validate image content
    try:
        image = Image.open(BytesIO(contents))
        image.load()
        image = image.convert("RGB")

    except (UnidentifiedImageError, OSError):
        raise HTTPException(
            status_code=400,
            detail="Invalid image file"
        )

    # Run YOLO detection
    try:
        result = await run_in_threadpool(
            detect_objects,
            image,
            confidence
        )

        return {
            "success": True,
            "filename": img.filename or "uploaded_image",
            **result
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Detection failed: {str(error)}"
        )

    finally:
        await img.close()
