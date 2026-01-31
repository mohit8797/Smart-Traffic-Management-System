import cv2
import numpy as np

# Example vehicle counts per lane (simulate Phase 4 output)
lane_counts = {
    "North": 18,
    "South": 5,
    "East": 22,
    "West": 8
}

# Parameters
max_green_time = 30  # seconds
min_green_time = 5   # seconds

# Normalize counts to green time
total_vehicles = sum(lane_counts.values())
green_times = {}
for lane, count in lane_counts.items():
    green_time = int((count / total_vehicles) * max_green_time)
    green_time = max(min_green_time, green_time)  # minimum 5 sec green
    green_times[lane] = green_time

print("Dynamic Green Light Times (seconds):")
for lane, time in green_times.items():
    print(f"{lane}: {time}s")

# Optional: Visual Simulation (simple GUI)
# Create blank frame
frame = np.zeros((400,600,3), dtype=np.uint8)
cv2.putText(frame, "Smart Traffic Signal Simulation", (50,50), 
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

# Draw lanes and signal colors
for idx, lane in enumerate(lane_counts.keys()):
    y = 100 + idx*70
    cv2.putText(frame, f"{lane} Lane", (50,y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)
    
    # Signal: Green if lane has max vehicles else Red
    if lane_counts[lane] == max(lane_counts.values()):
        color = (0,255,0)  # Green
    else:
        color = (0,0,255)  # Red
    
    cv2.circle(frame, (200, y-10), 15, color, -1)

cv2.imshow("Traffic Signal Simulation", frame)
cv2.waitKey(0)
cv2.destroyAllWindows()