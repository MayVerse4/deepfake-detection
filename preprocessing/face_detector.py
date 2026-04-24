import cv2
import mediapipe as mp
import numpy as np
from config import Config
from concurrent.futures import ThreadPoolExecutor


class FaceDetector:
    def __init__(self):
        self.mp_face = mp.solutions.face_detection
        self.detector = self.mp_face.FaceDetection(
            model_selection=1,
            min_detection_confidence=Config.FACE_CONFIDENCE_THRESHOLD
        )

    # =========================
    # PREPARE FRAME (ROBUST)
    # =========================
    def prepare_frame(self, frame):
        """
        Ensures:
        - uint8 format
        - 3-channel RGB
        """

        # Convert float → uint8
        if frame.dtype != np.uint8:
            frame = (frame * 255).clip(0, 255).astype("uint8")

        # Grayscale → RGB
        if len(frame.shape) == 2:
            frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)

        # RGBA → RGB
        elif frame.shape[2] == 4:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2RGB)

        # Assume BGR → convert to RGB
        elif frame.shape[2] == 3:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        return frame

    # =========================
    # DETECT SINGLE FRAME
    # =========================
    def detect_single(self, frame_data):
        try:
            # 🔥 ALWAYS use original_frame (HIGH RES)
            raw_frame = frame_data["original_frame"]

            frame = self.prepare_frame(raw_frame)

            results = self.detector.process(frame)

            detections = []

            if results.detections:
                h, w, _ = frame.shape

                for det in results.detections:
                    bbox = det.location_data.relative_bounding_box

                    x = int(bbox.xmin * w)
                    y = int(bbox.ymin * h)
                    bw = int(bbox.width * w)
                    bh = int(bbox.height * h)

                    confidence = float(det.score[0])

                    # Clamp values
                    x = max(0, x)
                    y = max(0, y)
                    bw = max(0, bw)
                    bh = max(0, bh)

                    # Apply filters from config
                    if confidence < Config.FACE_CONFIDENCE_THRESHOLD:
                        continue

                    if bw < Config.MIN_FACE_SIZE or bh < Config.MIN_FACE_SIZE:
                        continue

                    detections.append({
                        "bbox": [x, y, bw, bh],
                        "confidence": confidence
                    })

            frame_data["detections"] = detections
            return frame_data

        except Exception:
            frame_data["detections"] = []
            return frame_data

    # =========================
    # PARALLEL DETECTION
    # =========================
    def detect_faces(self, frame_data_list):
        with ThreadPoolExecutor(max_workers=Config.NUM_WORKERS) as executor:
            results = list(executor.map(self.detect_single, frame_data_list))

        return results