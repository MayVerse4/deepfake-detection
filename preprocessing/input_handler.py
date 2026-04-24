import os
import uuid


class InputHandler:
    def __init__(self):
        self.image_ext = [".jpg", ".jpeg", ".png"]
        self.video_ext = [".mp4", ".avi", ".mov", ".mkv"]

    # =========================
    # DETECT INPUT TYPE
    # =========================
    def detect_type(self, file_path):
        ext = os.path.splitext(file_path)[1].lower()

        if ext in self.image_ext:
            return "image"
        elif ext in self.video_ext:
            return "video"
        else:
            raise ValueError(f"Unsupported file type: {ext}")

    # =========================
    # GENERATE SAMPLE ID
    # =========================
    def generate_sample_id(self):
        return f"sample_{uuid.uuid4().hex[:6]}"

    # =========================
    # VALIDATE INPUT
    # =========================
    def validate(self, file_path):
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

    # =========================
    # MAIN HANDLER
    # =========================
    def process(self, file_path):
        self.validate(file_path)

        input_type = self.detect_type(file_path)
        sample_id = self.generate_sample_id()

        return {
            "path": file_path,
            "type": input_type,
            "sample_id": sample_id
        }