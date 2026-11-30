"""Settings for the no-CARLA autonomous-driving prototype."""

# 0 = laptop webcam. Or enter a video filename, e.g. "road_video.mp4".
CAMERA_SOURCE = 0

YOLO_MODEL = "yolov8n.pt"
YOLO_CONFIDENCE = 0.10

RELEVANT_CLASSES = {
    "person", "bicycle", "car", "motorcycle", "bus", "truck", "train"
}

# Confidence thresholds for this demonstration.
HIGH_RISK_CONFIDENCE = 0.35
MEDIUM_RISK_CONFIDENCE = 0.60

# Demonstration target speeds in km/h (virtual vehicle only).
LOW_RISK_SPEED = 30.0
MEDIUM_RISK_SPEED = 15.0
HIGH_RISK_SPEED = 5.0

CSV_OUTPUT = "results/evaluation.csv"
WINDOW_NAME = "Autonomous Driving - No CARLA"
