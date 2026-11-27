<<<<<<< HEAD
# AgriAI – YOLO Image Detection API

An AI-powered image detection backend built using **Python, FastAPI, and Ultralytics YOLO**. The application accepts uploaded images, detects trained objects, identifies their classes, calculates confidence scores, and returns annotated images with bounding boxes.

## Project Overview

AgriAI Image Detection is a computer vision module designed to identify objects and animals in uploaded images using a trained YOLO model.

### Key Features

- Image upload through FastAPI Swagger UI.
- YOLO-based object detection.
- Multiple object detection in a single image.
- Object class identification.
- Confidence score calculation.
- Bounding box coordinate extraction.
- Annotated image generation.
- Base64-encoded output image.
- REST API integration.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend framework |
| Uvicorn | ASGI server |
| Ultralytics YOLO | Object detection |
| PyTorch | Deep learning framework |
| OpenCV | Image processing |
| Pillow | Image handling |
| NumPy | Numerical operations |

## Project Structure

```text
Image_detection/
│
├── Backend/
│   ├── __init__.py
│   ├── main.py
│   ├── detector.py
│   └── schemas.py
│
├── Pickle files/
│   └── yolo_model_state.pkl
│
├── uploads/
├── outputs/
├── venv/
│
├── Animals-data-1.zip
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Annapurneswaraiah/Image_detection_Agriculuture.git
```

### 2. Navigate to the Project

```bash
cd Image_detection_Agriculuture
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the Application

Start the FastAPI server:

```bash
python -m uvicorn Backend.main:app --reload --port 8001
```

## API Documentation

Once the server starts, access the following endpoints:

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | API welcome message |
| `/health` | GET | Model health check |
| `/api/v1/health` | GET | Versioned model health check |
| `/api/v1/detection/predict` | POST | Upload image and perform detection |

### Swagger UI

Open:

```text
http://127.0.0.1:8001/docs
```

### Image Detection API

**Endpoint:**

```text
POST /api/v1/detection/predict
```

**Request format:** `multipart/form-data`

**Input parameters:**

| Parameter | Type | Description |
|---|---|---|
| `img` | File | Image to detect |
| `confidence` | Float | Detection confidence threshold (default: 0.25) |

Supported image formats:

- JPG / JPEG
- PNG
- WEBP

Maximum upload size: 10 MB.

## Detection Output

The API returns JSON containing:

- Success status.
- Uploaded filename.
- Total detected objects.
- Object class IDs and names.
- Confidence scores.
- Bounding box coordinates.
- Annotated image encoded in Base64.

### Example Response Structure

```json
{
  "success": true,
  "filename": "animal.jpg",
  "total_detections": 2,
  "detections": [
    {
      "class_id": 0,
      "class_name": "Animal",
      "confidence": 0.95,
      "bounding_box": {
        "x1": 120.5,
        "y1": 80.2,
        "x2": 350.7,
        "y2": 420.8
      }
    }
  ],
  "annotated_image": "BASE64_ENCODED_IMAGE"
}
```

*The response values above are illustrative, not actual model predictions.*

## Model Information

- Model format: Pickle (`.pkl`)
- Model framework: Ultralytics YOLO
- Task: Object Detection
- Inference device: CPU in the current development environment

The trained model is stored in:

```text
Pickle files/yolo_model_state.pkl
```

## Future Enhancements

- React-based image detection interface.
- Real-time camera detection.
- Detection history and analytics.
- Cloud deployment.
- Integration with the existing AgriAI platform.
- Agricultural field monitoring applications.

## Security Notes

- Only load trusted model pickle files.
- Do not upload secrets, API keys, or environment files to GitHub.
- Validate uploaded images before processing.
- Restrict API access appropriately before production deployment.

## Author

**Annapurneswaraiah**

GitHub: https://github.com/Annapurneswaraiah

---

**Project:** AgriAI – YOLO Image Detection API

**Purpose:** AI-powered computer vision and object detection.
=======
# AgriAI – YOLO Image Detection API

An AI-powered image detection backend built using **Python, FastAPI, and Ultralytics YOLO**. The application accepts uploaded images, detects trained objects, identifies their classes, calculates confidence scores, and returns annotated images with bounding boxes.

## Project Overview

AgriAI Image Detection is a computer vision module designed to identify objects and animals in uploaded images using a trained YOLO model.

### Key Features

- Image upload through FastAPI Swagger UI.
- YOLO-based object detection.
- Multiple object detection in a single image.
- Object class identification.
- Confidence score calculation.
- Bounding box coordinate extraction.
- Annotated image generation.
- Base64-encoded output image.
- REST API integration.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend framework |
| Uvicorn | ASGI server |
| Ultralytics YOLO | Object detection |
| PyTorch | Deep learning framework |
| OpenCV | Image processing |
| Pillow | Image handling |
| NumPy | Numerical operations |

## Project Structure

```text
Image_detection/
│
├── Backend/
│   ├── __init__.py
│   ├── main.py
│   ├── detector.py
│   └── schemas.py
│
├── Pickle files/
│   └── yolo_model_state.pkl
│
├── uploads/
├── outputs/
├── venv/
│
├── Animals-data-1.zip
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Annapurneswaraiah/Image_detection_Agriculuture.git
```

### 2. Navigate to the Project

```bash
cd Image_detection_Agriculuture
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the Application

Start the FastAPI server:

```bash
python -m uvicorn Backend.main:app --reload --port 8001
```

## API Documentation

Once the server starts, access the following endpoints:

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | API welcome message |
| `/health` | GET | Model health check |
| `/api/v1/health` | GET | Versioned model health check |
| `/api/v1/detection/predict` | POST | Upload image and perform detection |

### Swagger UI

Open:

```text
http://127.0.0.1:8001/docs
```

### Image Detection API

**Endpoint:**

```text
POST /api/v1/detection/predict
```

**Request format:** `multipart/form-data`

**Input parameters:**

| Parameter | Type | Description |
|---|---|---|
| `img` | File | Image to detect |
| `confidence` | Float | Detection confidence threshold (default: 0.25) |

Supported image formats:

- JPG / JPEG
- PNG
- WEBP

Maximum upload size: 10 MB.

## Detection Output

The API returns JSON containing:

- Success status.
- Uploaded filename.
- Total detected objects.
- Object class IDs and names.
- Confidence scores.
- Bounding box coordinates.
- Annotated image encoded in Base64.

### Example Response Structure

```json
{
  "success": true,
  "filename": "animal.jpg",
  "total_detections": 2,
  "detections": [
    {
      "class_id": 0,
      "class_name": "Animal",
      "confidence": 0.95,
      "bounding_box": {
        "x1": 120.5,
        "y1": 80.2,
        "x2": 350.7,
        "y2": 420.8
      }
    }
  ],
  "annotated_image": "BASE64_ENCODED_IMAGE"
}
```

*The response values above are illustrative, not actual model predictions.*

## Model Information

- Model format: Pickle (`.pkl`)
- Model framework: Ultralytics YOLO
- Task: Object Detection
- Inference device: CPU in the current development environment

The trained model is stored in:

```text
Pickle files/yolo_model_state.pkl
```

## Future Enhancements

- React-based image detection interface.
- Real-time camera detection.
- Detection history and analytics.
- Cloud deployment.
- Integration with the existing AgriAI platform.
- Agricultural field monitoring applications.

## Security Notes

- Only load trusted model pickle files.
- Do not upload secrets, API keys, or environment files to GitHub.
- Validate uploaded images before processing.
- Restrict API access appropriately before production deployment.

## Author

**Annapurneswaraiah**

GitHub: https://github.com/Annapurneswaraiah

---

**Project:** AgriAI – YOLO Image Detection API

**Purpose:** AI-powered computer vision and object detection.
>>>>>>> 573c6e3fb3e73e72a0c25b81455a6aa78c2c2e53
