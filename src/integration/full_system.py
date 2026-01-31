from ultralytics import YOLO
import cv2
import numpy as np
import os

# ----------------- PATHS -----------------
VIDEO_PATH = "data/videos/traffic_sample.mp4"
OUTPUT_PATH = "outputs/results/traffic_final.mp4"
MODEL_PATH = "models/yolov8n.pt"

# ----------------- LOAD MODEL -----------------
model = YOLO(MODEL_PATH)
model.to("cpu")

# ----------------- OPEN VIDEO -----------------
cap = cv2.VideoCapture(VIDEO_PATH)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))

# ----------------- OUTPUT VIDEO -----------------
os.makedirs("outputs/results", exist_ok=True)
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

# ----------------- PARAMETERS -----------------
count_line_position = int(height*0.7)
vehicle_ids = []
vehicle_count = 0

# ----------------- LANES -----------------
lanes = {
    "Left": {"x1": 0, "x2": width//2, "count":0},
    "Right": {"x1": width//2, "x2": width, "count":0}
}

print("Processing full system...")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # ---------- YOLO DETECTION ----------
    results = model(frame, conf=0.4, classes=[2,3,5,7])
    annotated_frame = results[0].plot()

    # Reset lane counts each frame
    for lane in lanes:
        lanes[lane]["count"] = 0

    # ---------- VEHICLE COUNTING ----------
    boxes = results[0].boxes.xyxy
    for box in boxes:
        x1, y1, x2, y2 = map(int, box)
        cx = int((x1 + x2)/2)
        cy = int((y1 + y2)/2)

        # Draw centroid
        cv2.circle(annotated_frame, (cx, cy), 5, (0,0,255), -1)

        # Check count line crossing
        if cy > count_line_position - 5 and cy < count_line_position + 5:
            if (cx, cy) not in vehicle_ids:
                vehicle_count += 1
                vehicle_ids.append((cx, cy))

        # Assign vehicle to lane
        if cx >= lanes["Left"]["x1"] and cx < lanes["Left"]["x2"]:
            lanes["Left"]["count"] += 1
        else:
            lanes["Right"]["count"] += 1

    # ---------- TRAFFIC SIGNAL LOGIC ----------
    total = sum([lanes[l]["count"] for l in lanes])
    green_times = {}
    max_green_time = 20
    min_green_time = 5
    for lane, info in lanes.items():
        if total>0:
            green_time = int((info["count"]/total) * max_green_time)
            green_time = max(min_green_time, green_time)
        else:
            green_time = min_green_time
        green_times[lane] = green_time

    # ---------- DRAW SIGNALS ----------
    for idx, lane in enumerate(lanes):
        y = 50 + idx*50
        # Lane label
        cv2.putText(annotated_frame, f"{lane} Lane", (50, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)
        # Green if lane has max count
        if lanes[lane]["count"] == max([lanes[l]["count"] for l in lanes]):
            color = (0,255,0)  # Green
        else:
            color = (0,0,255)  # Red
        cv2.circle(annotated_frame, (200, y-5), 15, color, -1)
        # Display green time
        cv2.putText(annotated_frame, f"{green_times[lane]}s", (250, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,255), 2)

    # ---------- DISPLAY TOTAL VEHICLES ----------
    cv2.putText(annotated_frame, f"Total Vehicles: {vehicle_count}", (50, height-30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0),2)

    # Write frame to video
    out.write(annotated_frame)

cap.release()
out.release()
print("Final video saved at:", OUTPUT_PATH)
