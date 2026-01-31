from ultralytics import YOLO
import shutil
import os

# Download model (auto-downloads if not present)
model = YOLO("yolov8n.pt")

# Create models folder if not exists
os.makedirs("models", exist_ok=True)

# Copy model to project models folder
shutil.copy(model.ckpt_path, "models/yolov8n.pt")

print("YOLOv8 model downloaded and saved in models/ folder")