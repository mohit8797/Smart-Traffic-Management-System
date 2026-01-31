# import streamlit as st
# from ultralytics import YOLO
# import cv2
# import tempfile
# import os

# # ----------------- TITLE -----------------
# st.title("Smart Traffic Management System")
# st.write("Upload a traffic video and get real-time vehicle detection and counting!")

# # ----------------- UPLOAD VIDEO -----------------
# uploaded_file = st.file_uploader("Upload Traffic Video", type=["mp4", "avi"])

# if uploaded_file is not None:
#     # Save uploaded video to temporary file
#     tfile = tempfile.NamedTemporaryFile(delete=False)
#     tfile.write(uploaded_file.read())
#     VIDEO_PATH = tfile.name

#     st.video(VIDEO_PATH)  # show uploaded video

#     # ----------------- LOAD MODEL -----------------
#     MODEL_PATH = "models/yolov8n.pt"
#     model = YOLO(MODEL_PATH)
#     model.to("cpu")

#     # ----------------- OUTPUT VIDEO -----------------
#     OUTPUT_PATH = "outputs/results/streamlit_output.mp4"
#     os.makedirs("outputs/results", exist_ok=True)

#     cap = cv2.VideoCapture(VIDEO_PATH)
#     width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#     height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
#     fps = int(cap.get(cv2.CAP_PROP_FPS))

#     fourcc = cv2.VideoWriter_fourcc(*"mp4v")
#     out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

#     vehicle_count = 0
#     vehicle_ids = []
#     count_line_position = int(height*0.7)

#     progress_text = "Processing video..."
#     my_bar = st.progress(0, text=progress_text)
#     total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

#     frame_num = 0
#     stframe = st.empty()  # placeholder for frames

#     while cap.isOpened():
#         ret, frame = cap.read()
#         if not ret:
#             break
#         results = model(frame, conf=0.4, classes=[2,3,5,7])
#         annotated_frame = results[0].plot()

#         # Vehicle counting (simple centroid method)
#         boxes = results[0].boxes.xyxy
#         for box in boxes:
#             x1, y1, x2, y2 = map(int, box)
#             cx = int((x1 + x2)/2)
#             cy = int((y1 + y2)/2)
#             cv2.circle(annotated_frame, (cx, cy), 5, (0,0,255), -1)

#             if cy > count_line_position - 5 and cy < count_line_position + 5:
#                 if (cx, cy) not in vehicle_ids:
#                     vehicle_count += 1
#                     vehicle_ids.append((cx, cy))

#         # Draw count line and vehicle count
#         cv2.line(annotated_frame, (0, count_line_position), (width, count_line_position), (255,0,0), 2)
#         cv2.putText(annotated_frame, f"Vehicles: {vehicle_count}", (50,50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

#         # Write frame to output video
#         out.write(annotated_frame)

#         # Show frame in Streamlit (resize for speed)
#         frame_small = cv2.resize(annotated_frame, (640,360))
#         stframe.image(cv2.cvtColor(frame_small, cv2.COLOR_BGR2RGB))

#         frame_num += 1
#         my_bar.progress(frame_num / total_frames)

#     cap.release()
#     out.release()

#     st.success(f"Processing complete! Total Vehicles: {vehicle_count}")
#     st.video(OUTPUT_PATH)





# import streamlit as st
# from ultralytics import YOLO
# import cv2
# import tempfile
# import os
# import time

# # ----------------- PAGE CONFIG -----------------
# st.set_page_config(
#     page_title="Smart Traffic Management System",
#     page_icon="🚗",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # ----------------- HEADER -----------------
# st.markdown('<h1 class="main-title">🚦 Smart Traffic Management System</h1>', unsafe_allow_html=True)
# st.markdown('<p class="subtitle">🎥 Upload a traffic video and experience real-time AI-powered vehicle detection and counting!</p>', unsafe_allow_html=True)

# # ----------------- SIDEBAR -----------------
# with st.sidebar:
#     st.markdown("### ⚙️ Configuration")
#     confidence_threshold = st.slider("🎯 Detection Confidence", 0.1, 1.0, 0.4, 0.05)
#     count_line_pos = st.slider("📏 Counting Line Position", 0.3, 0.9, 0.7, 0.05)
#     st.markdown("---")
#     st.markdown("### 📊 About")
#     st.info("""
#     This system uses **YOLOv8** AI model to:
#     - 🔍 Detect vehicles in real-time
#     - 📈 Count traffic flow
#     - 🎨 Annotate video with bounding boxes
#     - 📊 Generate analytics
#     """)

# # ----------------- UPLOAD VIDEO -----------------
# uploaded_file = st.file_uploader("Upload Your Traffic Video", type=["mp4", "avi", "mov", "mkv"])

# if uploaded_file is not None:
#     # Save uploaded video temporarily
#     tfile = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
#     tfile.write(uploaded_file.read())
#     VIDEO_PATH = tfile.name

#     st.video(VIDEO_PATH)

#     process_button = st.button("🚀 Start Processing")
    
#     if process_button:
#         # ----------------- LOAD YOLO -----------------
#         MODEL_PATH = "models/yolov8n.pt"
#         if not os.path.exists(MODEL_PATH):
#             st.error(f"❌ Model not found at {MODEL_PATH}")
#             st.stop()
        
#         with st.spinner("🤖 Loading YOLO model..."):
#             model = YOLO(MODEL_PATH)
#             model.to("cpu")
#             time.sleep(0.5)
#         st.success("✅ Model loaded successfully!")
        
#         # ----------------- VIDEO CAPTURE -----------------
#         cap = cv2.VideoCapture(VIDEO_PATH)
#         width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#         height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
#         fps = int(cap.get(cv2.CAP_PROP_FPS))
#         total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

#         # Output path
#         OUTPUT_PATH = "outputs/results/streamlit_output.mp4"
#         os.makedirs("outputs/results", exist_ok=True)
#         fourcc = cv2.VideoWriter_fourcc(*"mp4v")
#         out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

#         # ----------------- VEHICLE COUNTING -----------------
#         vehicle_count = 0
#         vehicle_ids = set()  # Use set for uniqueness
#         count_line_position = int(height * count_line_pos)
        
#         # Progress UI
#         progress_bar = st.progress(0)
#         status_text = st.empty()
#         stframe = st.empty()  # Placeholder for real-time display

#         frame_num = 0
#         while cap.isOpened():
#             ret, frame = cap.read()
#             if not ret:
#                 break

#             # YOLO Detection
#             results = model(frame, conf=confidence_threshold, classes=[2,3,5,7])
#             annotated_frame = results[0].plot()

#             # Vehicle counting
#             boxes = results[0].boxes.xyxy
#             for box in boxes:
#                 x1, y1, x2, y2 = map(int, box)
#                 cx = int((x1 + x2) / 2)
#                 cy = int((y1 + y2) / 2)
#                 cv2.circle(annotated_frame, (cx, cy), 5, (0, 0, 255), -1)
#                 if count_line_position - 5 < cy < count_line_position + 5:
#                     if (cx, cy) not in vehicle_ids:
#                         vehicle_count += 1
#                         vehicle_ids.add((cx, cy))

#             # Draw counting line and count
#             cv2.line(annotated_frame, (0, count_line_position), (width, count_line_position), (255,0,0), 3)
#             cv2.putText(annotated_frame, f"Vehicles Detected: {vehicle_count}", (20,50),
#                         cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
            
#             # Write frame to output video
#             out.write(annotated_frame)

#             # Display real-time frame in Streamlit
#             frame_small = cv2.resize(annotated_frame, (640, 360))
#             stframe.image(cv2.cvtColor(frame_small, cv2.COLOR_BGR2RGB), channels="RGB")

#             # Update progress every 5 frames
#             frame_num += 1
#             if frame_num % 5 == 0 or frame_num == total_frames:
#                 progress_bar.progress(frame_num / total_frames)
#                 status_text.text(f"Processing frame {frame_num}/{total_frames} | Vehicles: {vehicle_count}")

#         cap.release()
#         out.release()
#         progress_bar.empty()
#         status_text.empty()

#         st.success(f"✅ Processing Complete! Total Vehicles Detected: {vehicle_count}")
#         st.balloons()
#         st.video(OUTPUT_PATH)

#         # Download button
#         with open(OUTPUT_PATH, "rb") as file:
#             st.download_button("📥 Download Processed Video", data=file,
#                                file_name="traffic_analysis.mp4", mime="video/mp4")



import streamlit as st
from ultralytics import YOLO
import cv2
import tempfile
import os
import time

# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="Smart Traffic Management System",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------- CUSTOM CSS -----------------
st.markdown("""
<style>
/* Main background with animated gradient */
.stApp {
    background: linear-gradient(-45deg, #ee7752, #e73c7e, #23a6d5, #23d5ab);
    background-size: 400% 400%;
    animation: gradient 15s ease infinite;
}

@keyframes gradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Title styling with glow effect */
.main-title {
    font-size: 3.5rem;
    font-weight: 800;
    text-align: center;
    color: #ffffff;
    text-shadow: 0 0 20px rgba(255,255,255,0.5),
                 0 0 40px rgba(255,255,255,0.3);
    margin-bottom: 1rem;
    animation: fadeInDown 1s ease-out;
}

@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-50px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Subtitle styling */
.subtitle {
    font-size: 1.3rem;
    text-align: center;
    color: #f0f0f0;
    margin-bottom: 2rem;
    animation: fadeIn 1.5s ease-out;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

/* Upload section styling */
.upload-section {
    background: rgba(255, 255, 255, 0.95);
    padding: 3rem;
    border-radius: 20px;
    box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
    backdrop-filter: blur(4px);
    border: 1px solid rgba(255, 255, 255, 0.18);
    margin: 2rem auto;
    max-width: 800px;
    animation: slideUp 1s ease-out;
}

@keyframes slideUp {
    from { opacity: 0; transform: translateY(50px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Stats card styling */
.stats-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 2rem;
    border-radius: 15px;
    color: white;
    text-align: center;
    box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
}

.stats-number { font-size: 3rem; font-weight: bold; margin: 0; }
.stats-label { font-size: 1.2rem; margin-top: 0.5rem; }

/* Video container */
.video-container {
    background: rgba(0, 0, 0, 0.8);
    padding: 2rem;
    border-radius: 20px;
    box-shadow: 0 10px 50px rgba(0,0,0,0.5);
    margin: 2rem 0;
}

/* Upload icon animation */
@keyframes bounce { 0%,100%{transform:translateY(0);}50%{transform:translateY(-20px);} }
.upload-icon { font-size: 4rem; text-align: center; animation: bounce 2s ease-in-out infinite; }

/* Processing animation */
@keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
.processing-spinner { display: inline-block; animation: spin 1s linear infinite; }

/* Success message styling */
.success-message {
    background: linear-gradient(135deg, #00b09b, #96c93d);
    color: white; padding: 1.5rem; border-radius: 10px;
    font-size: 1.2rem; font-weight: 600; text-align: center;
    box-shadow: 0 5px 15px rgba(0,0,0,0.3);
    animation: slideIn 0.5s ease-out;
}

@keyframes slideIn {
    from { opacity: 0; transform: translateX(-100px); }
    to { opacity: 1; transform: translateX(0); }
}

/* Hide Streamlit branding */
#MainMenu {visibility: hidden;} footer {visibility: hidden;}

/* Custom button styling */
.stButton>button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white; border: none; padding: 0.75rem 2rem;
    font-size: 1.1rem; font-weight: 600; border-radius: 50px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2); transition: all 0.3s ease;
}
.stButton>button:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(0,0,0,0.3); }

/* File uploader styling */
.stFileUploader {
    background: rgba(255, 255, 255, 0.1);
    border: 2px dashed rgba(255, 255, 255, 0.5);
    border-radius: 15px; padding: 2rem;
}

/* Progress bar customization */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
}
</style>
""", unsafe_allow_html=True)

# ----------------- HEADER SECTION -----------------
st.markdown('<h1 class="main-title">🚦 Smart Traffic Management System</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">🎥 Upload a traffic video and experience real-time AI-powered vehicle detection and counting!</p>', unsafe_allow_html=True)

# ----------------- SIDEBAR -----------------
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    confidence_threshold = st.slider("🎯 Detection Confidence", 0.1, 1.0, 0.4, 0.05)
    count_line_pos = st.slider("📏 Counting Line Position", 0.3, 0.9, 0.7, 0.05)
    st.markdown("---")
    st.markdown("### 📊 About")
    st.info("This system uses YOLOv8 to detect vehicles in real-time, count traffic flow, and annotate video with analytics.")

# ----------------- UPLOAD SECTION -----------------
st.markdown('<div class="upload-section">', unsafe_allow_html=True)
col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.markdown('<div class="upload-icon">🎬</div>', unsafe_allow_html=True)
    st.markdown("### Upload Your Traffic Video")
uploaded_file = st.file_uploader("Choose a video file", type=["mp4","avi","mov","mkv"])
st.markdown('</div>', unsafe_allow_html=True)

# ----------------- PROCESSING -----------------
if uploaded_file is not None:
    tfile = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
    tfile.write(uploaded_file.read())
    VIDEO_PATH = tfile.name

    col1, col2 = st.columns([2,1])
    with col1:
        st.markdown("### 📹 Original Video")
        st.markdown('<div class="video-container">', unsafe_allow_html=True)
        st.video(VIDEO_PATH)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        process_button = st.button("🚀 Start Processing", use_container_width=True)

    if process_button:
        # Load YOLO
        MODEL_PATH = "models/yolov8n.pt"
        if not os.path.exists(MODEL_PATH):
            st.error(f"Model not found at {MODEL_PATH}")
            st.stop()
        model = YOLO(MODEL_PATH)
        model.to("cpu")
        st.success("✅ Model loaded!")

        cap = cv2.VideoCapture(VIDEO_PATH)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        OUTPUT_PATH = "outputs/results/streamlit_output.mp4"
        os.makedirs("outputs/results", exist_ok=True)
        out = cv2.VideoWriter(OUTPUT_PATH, cv2.VideoWriter_fourcc(*"mp4v"), fps, (width,height))

        vehicle_count = 0
        vehicle_ids = set()
        count_line_position = int(height * count_line_pos)

        stframe = st.empty()
        progress_bar = st.progress(0)
        status_text = st.empty()

        frame_num = 0
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret: break

            results = model(frame, conf=confidence_threshold, classes=[2,3,5,7])
            annotated_frame = results[0].plot()

            # Vehicle counting
            boxes = results[0].boxes.xyxy
            for box in boxes:
                x1,y1,x2,y2 = map(int,box)
                cx = int((x1+x2)/2)
                cy = int((y1+y2)/2)
                cv2.circle(annotated_frame,(cx,cy),5,(0,0,255),-1)
                if count_line_position-5 < cy < count_line_position+5:
                    if (cx,cy) not in vehicle_ids:
                        vehicle_count +=1
                        vehicle_ids.add((cx,cy))

            # Count line + stats
            cv2.line(annotated_frame,(0,count_line_position),(width,count_line_position),(255,0,0),3)
            cv2.putText(annotated_frame,f"Vehicles Detected: {vehicle_count}",(20,50),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

            out.write(annotated_frame)

            # Show real-time
            frame_small = cv2.resize(annotated_frame,(640,360))
            stframe.image(cv2.cvtColor(frame_small, cv2.COLOR_BGR2RGB), channels="RGB")

            frame_num +=1
            if frame_num % 5 ==0 or frame_num==total_frames:
                progress_bar.progress(frame_num/total_frames)
                status_text.text(f"Processing frame {frame_num}/{total_frames} | Vehicles: {vehicle_count}")

        cap.release()
        out.release()
        progress_bar.empty()
        status_text.empty()

        st.success(f"✅ Processing Complete! Total Vehicles Detected: {vehicle_count}")
        st.balloons()
        st.video(OUTPUT_PATH)
        with open(OUTPUT_PATH,"rb") as f:
            st.download_button("📥 Download Processed Video",f,"traffic_analysis.mp4","video/mp4")