"""Module 2: YOLOv8 road-object detection and confidence scores."""

from ultralytics import YOLO
import cv2
import config


class ObjectDetector:
    def __init__(self):
        print("[Module 2] Loading YOLOv8...")
        self.model = YOLO(config.YOLO_MODEL)
        print("[Module 2] YOLOv8 ready.")

    def detect(self, frame):
        results = self.model.predict(
            source=frame,
            conf=config.YOLO_CONFIDENCE,
            verbose=False
        )

        detections = []
        annotated_frame = frame.copy()

        for result in results:
            if result.boxes is None:
                continue

            for box in result.boxes:
                class_id = int(box.cls[0].item())
                confidence = float(box.conf[0].item())
                label = self.model.names[class_id]

                if label not in config.RELEVANT_CLASSES:
                    continue

                x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())

                detections.append({
                    "label": label,
                    "confidence": confidence,
                    "bbox": (x1, y1, x2, y2)
                })

                cv2.rectangle(
                    annotated_frame, (x1, y1), (x2, y2),
                    (0, 255, 0), 2
                )
                cv2.putText(
                    annotated_frame,
                    f"{label}: {confidence:.2f}",
                    (x1, max(25, y1 - 8)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 255, 0), 2
                )

        return detections, annotated_frame
