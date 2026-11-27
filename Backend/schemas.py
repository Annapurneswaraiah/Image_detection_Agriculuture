
from pydantic import BaseModel
from typing import List


class BoundingBox(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float


class DetectionItem(BaseModel):
    class_id: int
    class_name: str
    confidence: float
    bounding_box: BoundingBox


class DetectionResponse(BaseModel):
    success: bool
    filename: str
    total_detections: int
    detections: List[DetectionItem]
    annotated_image: str
