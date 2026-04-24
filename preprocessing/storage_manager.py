import os
import json
import numpy as np
import cv2
from config import Config


class StorageManager:
    def __init__(self):
        self.base_dir = Config.OUTPUT_DIR
        os.makedirs(self.base_dir, exist_ok=True)

    # =========================
    # SAMPLE CREATION
    # =========================
    def create_sample_folder(self, sample_id, input_type):
        """
        Creates full folder structure for a sample
        """
        root = os.path.join(self.base_dir, f"{input_type}s", sample_id).replace("\\", "/")

        structure = {
            "input": os.path.join(root, "input"),
            "frames": os.path.join(root, "frames"),
            "faces": os.path.join(root, "faces"),
            "frequency": os.path.join(root, "frequency"),
            "sequences": os.path.join(root, "sequences"),
            "metadata": os.path.join(root, "metadata"),
            "logs": os.path.join(root, "logs")
        }

        # Add audio only for video
        if input_type == "video":
            structure["audio_raw"] = os.path.join(root, "audio", "raw")
            structure["audio_features"] = os.path.join(root, "audio", "features")

        # Create directories
        for path in structure.values():
            os.makedirs(path, exist_ok=True)

        return root, structure

    # =========================
    # SAVE INPUT FILE
    # =========================
    def save_input(self, src_path, dest_folder):
        filename = os.path.basename(src_path)
        dest_path = os.path.join(dest_folder, filename)

        with open(src_path, "rb") as fsrc:
            with open(dest_path, "wb") as fdst:
                fdst.write(fsrc.read())

        return dest_path

    # =========================
    # SAVE FRAMES / FACES
    # =========================
    def save_images(self, images, folder, prefix):
        paths = []

        for i, img in enumerate(images):
            filename = f"{prefix}_{i:04d}.jpg"
            path = os.path.join(folder, filename)

            cv2.imwrite(path, img)
            paths.append(path)

        return paths

    # =========================
    # SAVE TRACKED FACES
    # =========================
    def save_faces_with_ids(self, faces, folder):
        """
        faces = list of dicts:
        { "image": face_img, "track_id": id }
        """
        paths = []

        for i, face in enumerate(faces):
            filename = f"face_{i:04d}_id{face['track_id']}.jpg"
            path = os.path.join(folder, filename)

            cv2.imwrite(path, face["image"])
            paths.append(path)

        return paths

    # =========================
    # SAVE NUMPY ARRAYS
    # =========================
    def save_numpy(self, arrays, folder, prefix):
        paths = []

        for i, arr in enumerate(arrays):
            filename = f"{prefix}_{i:04d}.npy"
            path = os.path.join(folder, filename)

            np.save(path, arr)
            paths.append(path)

        return paths

    # =========================
    # SAVE AUDIO
    # =========================
    def save_audio(self, audio_path, dest_folder):
        filename = os.path.basename(audio_path)
        dest_path = os.path.join(dest_folder, filename)

        with open(audio_path, "rb") as fsrc:
            with open(dest_path, "wb") as fdst:
                fdst.write(fsrc.read())

        return dest_path

    # =========================
    # SAVE METADATA
    # =========================
    def save_metadata(self, data, folder, filename="metadata.json"):
        path = os.path.join(folder, filename)

        with open(path, "w") as f:
            json.dump(data, f, indent=4)

        return path