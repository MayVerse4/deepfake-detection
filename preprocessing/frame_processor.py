import cv2
from config import Config


class FrameProcessor:
    def __init__(self):
        self.size = Config.IMAGE_SIZE

    def process_frames(self, frames):
        processed = []

        for frame in frames:
            try:
                # Resize
                resized = cv2.resize(frame, (self.size, self.size))

                # Convert BGR → RGB
                rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

                # Normalize (0–1)
                normalized = rgb / 255.0

                processed.append(normalized)

            except Exception as e:
                # Skip corrupted frame
                continue

        return processed