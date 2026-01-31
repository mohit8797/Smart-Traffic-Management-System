from ultralytics import YOLO
import cv2
import os

# -----------------------------
# Paths
# -----------------------------
MODEL_PATH = "models/yolov8n.pt"
IMAGE_PATH = "data/images/test.jpg"
OUTPUT_PATH = "outputs/results/yolo_test.jpg"

# -----------------------------
# Load YOLOv8 model (CPU)
# -----------------------------
model = YOLO(MODEL_PATH)

# -----------------------------
# Load image
# -----------------------------
img = cv2.imread(IMAGE_PATH)

if img is None:
    raise FileNotFoundError(f"Image not found at {IMAGE_PATH}")

# -----------------------------
# Run detection
# -----------------------------
results = model(img, conf=0.4)

# -----------------------------
# Annotate image
# -----------------------------
annotated_img = results[0].plot()

# -----------------------------
# Save output (macOS safe)
# -----------------------------
os.makedirs("outputs/results", exist_ok=True)
cv2.imwrite(OUTPUT_PATH, annotated_img)

print(f"✅ YOLO detection completed")
print(f"📸 Output saved at: {OUTPUT_PATH}")