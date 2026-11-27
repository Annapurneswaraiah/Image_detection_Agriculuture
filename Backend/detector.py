
import pickle
import base64
from pathlib import Path
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image, UnidentifiedImageError


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model path
MODEL_PATH = BASE_DIR / "Pickle files" / "yolo_model_state.pkl"


# Load model only once
@lru_cache(maxsize=1)
def load_model():

    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"YOLO model file not found: {MODEL_PATH}"
        )

    try:
        # Only load a pickle file from a trusted source.
        with open(MODEL_PATH, "rb") as file:
            model = pickle.load(file)

        if not callable(getattr(model, "predict", None)):
            raise TypeError(
                "Loaded object does not have a predict() method."
            )

        return model

    except Exception as error:
        raise RuntimeError(
            f"Failed to load YOLO model: {error}"
        ) from error


# Object detection function
def detect_objects(
    image: Image.Image,
    confidence: float = 0.25
):

    if not isinstance(image, Image.Image):
        raise TypeError("Input must be a PIL Image.")

    if not 0 <= confidence <= 1:
        raise ValueError("Confidence must be between 0 and 1.")

    model = load_model()

    # Convert image to RGB NumPy array
    image = image.convert("RGB")
    image_array = np.array(image)

    # Run YOLO prediction on CPU
    results = model.predict(
        source=image_array,
        conf=confidence,
        device="cpu",
        verbose=False
    )

    if not results:
        raise RuntimeError("YOLO returned no prediction results.")

    result = results[0]

    detections = []

    # Extract detected objects
    if result.boxes is not None and len(result.boxes) > 0:

        boxes = result.boxes.xyxy.cpu().numpy()
        class_ids = result.boxes.cls.cpu().numpy()
        scores = result.boxes.conf.cpu().numpy()

        for box, class_id, score in zip(
            boxes, class_ids, scores
        ):

            class_id = int(class_id)

            class_name = result.names.get(
                class_id, str(class_id)
            ) if isinstance(result.names, dict) else result.names[class_id]

            detections.append({
                "class_id": class_id,
                "class_name": class_name,
                "confidence": round(float(score), 4),
                "bounding_box": {
                    "x1": round(float(box[0]), 2),
                    "y1": round(float(box[1]), 2),
                    "x2": round(float(box[2]), 2),
                    "y2": round(float(box[3]), 2)
                }
            })

    # Generate annotated image
    annotated_image = result.plot()

    # Encode annotated image
    success, encoded_image = cv2.imencode(
        ".jpg",
        annotated_image
    )

    if not success:
        raise RuntimeError(
            "Failed to encode annotated image."
        )

    image_base64 = base64.b64encode(
        encoded_image.tobytes()
    ).decode("utf-8")

    return {
        "total_detections": len(detections),
        "detections": detections,
        "annotated_image": image_base64
    }
