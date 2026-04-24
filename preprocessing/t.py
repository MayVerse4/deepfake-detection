from video_processor import VideoProcessor
from frame_processor import FrameProcessor
from quality_checker import QualityChecker

vp = VideoProcessor()
fp = FrameProcessor()
qc = QualityChecker()

# Step 1: Extract raw frames
raw_frames = vp.extract_frames("test.MOV")

# Step 2: Process frames (resize + normalize)
processed_frames = fp.process_frames(raw_frames)

# Step 3: Build frame_data (FINAL STRUCTURE)
frame_data = []
for i in range(len(processed_frames)):
    frame_data.append({
        "original_frame": raw_frames[i],   # HIGH RES
        "frame": processed_frames[i]       # 224x224
    })

# Step 4: Run quality checker
frame_data, stats = qc.process_frames(frame_data)

# =========================
# DEBUG OUTPUT
# =========================
print("Total raw frames:", len(raw_frames))
print("After quality check:", len(frame_data))
print("Stats:", stats)

# Check few samples
print("\nSample frame data:")
for i in range(min(3, len(frame_data))):
    print({
        "blur_score": frame_data[i]["blur_score"],
        "blur_level": frame_data[i]["blur_level"],
        "is_blurry": frame_data[i]["is_blurry"]
    })