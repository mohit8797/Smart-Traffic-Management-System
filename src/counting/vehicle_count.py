# from ultralytics import YOLO
# import cv2
# import os
# import numpy as np

# # Paths
# VIDEO_PATH = "data/videos/traffic_sample.mp4"
# OUTPUT_PATH = "outputs/results/traffic_counted.mp4"
# MODEL_PATH = "models/yolov8n.pt"

# # Load YOLO model (CPU)
# model = YOLO(MODEL_PATH)
# model.to("cpu")

# # Open video
# cap = cv2.VideoCapture(VIDEO_PATH)

# # Get video properties
# width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# fps = int(cap.get(cv2.CAP_PROP_FPS))

# # Output writer
# fourcc = cv2.VideoWriter_fourcc(*"mp4v")
# out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

# # Count variables
# vehicle_count = 0
# vehicle_ids = []  # list of counted vehicles (simple approach)
# count_line_position = int(height * 0.7)  # line near bottom

# print("Counting vehicles...")

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break

#     results = model(frame, conf=0.4, classes=[2,3,5,7])
#     annotated_frame = results[0].plot()

#     # Simple centroid counting
#     boxes = results[0].boxes.xyxy  # [[x1,y1,x2,y2], ...]
#     for box in boxes:
#         x1, y1, x2, y2 = map(int, box)
#         cx = int((x1 + x2)/2)
#         cy = int((y1 + y2)/2)

#         # Draw centroid
#         cv2.circle(annotated_frame, (cx, cy), 5, (0,0,255), -1)

#         # Check if vehicle crosses line
#         if cy > count_line_position - 5 and cy < count_line_position + 5:
#             if (cx, cy) not in vehicle_ids:
#                 vehicle_count += 1
#                 vehicle_ids.append((cx, cy))

#     # Draw count line
#     cv2.line(annotated_frame, (0, count_line_position), (width, count_line_position), (255,0,0), 2)
#     # Display vehicle count
#     cv2.putText(annotated_frame, f"Vehicles: {vehicle_count}", (50,50),
#                 cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

#     out.write(annotated_frame)

# cap.release()
# out.release()
# print("Output saved at:", OUTPUT_PATH)


from ultralytics import YOLO
import cv2
import os
import numpy as np

# Paths
VIDEO_PATH = "data/videos/traffic_sample.mp4"
OUTPUT_PATH = "outputs/results/traffic_counted.mp4"
MODEL_PATH = "models/yolov8n.pt"

# Load YOLO model (CPU)
model = YOLO(MODEL_PATH)
model.to("cpu")

# Open video
cap = cv2.VideoCapture(VIDEO_PATH)
if not cap.isOpened():
    raise IOError(f"Cannot open video: {VIDEO_PATH}")

# Get video properties
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))
if fps == 0:  # fallback
    fps = 30

# Output writer
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

# Count variables
vehicle_count = 0
vehicle_ids = []
count_line_position = int(height * 0.7)  # line near bottom
line_offset = 5  # tolerance for crossing line

print("Counting vehicles...")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, conf=0.4, classes=[2,3,5,7])  # car, motorcycle, bus, truck
    annotated_frame = results[0].plot()

    # Convert to uint8 BGR if needed
    if annotated_frame.dtype != np.uint8:
        annotated_frame = (annotated_frame * 255).astype(np.uint8)
    
    # Vehicle counting
    boxes = results[0].boxes.xyxy
    for box in boxes:
        x1, y1, x2, y2 = map(int, box)
        cx = int((x1 + x2) / 2)
        cy = int((y1 + y2) / 2)

        cv2.circle(annotated_frame, (cx, cy), 5, (0,0,255), -1)

        # Count if crosses line
        if count_line_position - line_offset < cy < count_line_position + line_offset:
            if cx not in [vid[0] for vid in vehicle_ids]:  # simple check on x only
                vehicle_count += 1
                vehicle_ids.append((cx, cy))

    # Draw count line
    cv2.line(annotated_frame, (0, count_line_position), (width, count_line_position), (255,0,0), 2)
    cv2.putText(annotated_frame, f"Vehicles: {vehicle_count}", (50,50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    out.write(annotated_frame)

cap.release()
out.release()
print("Output saved at:", OUTPUT_PATH)