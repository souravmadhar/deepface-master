# run_deepface.py

from deepface import DeepFace

print("🚀 Starting webcam face recognition using DeepFace...")

DeepFace.stream(
    db_path="faces",              # folder containing face images
    detector_backend="opencv",    # lightweight detector
    model_name="VGG-Face"         # optional, default model
)
