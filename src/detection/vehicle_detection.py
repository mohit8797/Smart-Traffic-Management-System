from ultralytics import YOLO
import cv2
import os

# Paths
VIDEO_PATH = "data/videos/traffic_sample.mp4"
OUTPUT_PATH = "outputs/results/traffic_output.mp4"
MODEL_PATH = "models/yolov8n.pt"

# Load YOLO model (CPU)
model = YOLO(MODEL_PATH)
model.to("cpu")

# Open video
cap = cv2.VideoCapture(VIDEO_PATH)

# Get video properties
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))

# Create output directory if not exists
os.makedirs("outputs/results", exist_ok=True)

# Video writer
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

print("Processing video...")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # YOLO inference
    results = model(frame, conf=0.4, classes=[2, 3, 5, 7])

    # Draw detections
    annotated_frame = results[0].plot()

    # Write frame
    out.write(annotated_frame)

cap.release()
out.release()

print("Video saved at:", OUTPUT_PATH)