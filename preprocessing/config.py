class Config:
    # ========================
    # PATHS
    # ========================
    OUTPUT_DIR = "processed_data"

    # ========================
    # IMAGE / FRAME SETTINGS
    # ========================
    IMAGE_SIZE = 224
    FRAME_RATE = 5  # frames per second

    # ========================
    # SEQUENCE SETTINGS
    # ========================
    SEQUENCE_LENGTH = 16

    # ========================
    # FACE FILTERING
    # ========================
    MIN_FACE_SIZE = 50  # pixels
    FACE_CONFIDENCE_THRESHOLD = 0.5

    # ========================
    # BLUR DETECTION
    # ========================
    BLUR_THRESHOLD = 100  # Laplacian variance

    # ========================
    # TRACKING
    # ========================
    USE_DEEPSORT = True
    MAX_TRACK_LOST = 5

    # ========================
    # STORAGE
    # ========================
    SAVE_FORMAT = {
        "image": "jpg",
        "array": "npy",
        "audio": "wav"
    }

    # ========================
    # PARALLEL PROCESSING
    # ========================
    NUM_WORKERS = 4  # adjust based on CPU

    # ========================
    # LIMITS (safety)
    # ========================
    MAX_FRAMES = 500  # prevent huge videos