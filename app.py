import cv2
import mediapipe as mp
import time
import pandas as pd

# Setup MediaPipe
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)
mp_drawing = mp.solutions.drawing_utils

# Setup Webcam
cap = cv2.VideoCapture(0)
prev_time, total_frames, attentive_frames = 0, 0, 0
attention_log = []
start_time = time.time()

try:
    while True:
        ret, frame = cap.read()
        if not ret: break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb_frame)

        frame_attentive = False
        status = "No Face"
        color = (255, 255, 255)

        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                # Actual Math Logic [cite: 64, 66]
                nose = face_landmarks.landmark[1]
                left_eye = face_landmarks.landmark[33]
                right_eye = face_landmarks.landmark[263]
                chin = face_landmarks.landmark[152]

                nose_x, nose_y = int(nose.x * w), int(nose.y * h)
                eye_center_x = int(((left_eye.x + right_eye.x) / 2) * w)
                chin_y = int(chin.y * h)
                
                # =========================
                # EYE TRACKING LOGIC
                # =========================
                # Landmarks for Left Eye (Upper: 159, Lower: 145)
                # Landmarks for Right Eye (Upper: 386, Lower: 374)
                left_eye_top = face_landmarks.landmark[159].y
                left_eye_bottom = face_landmarks.landmark[145].y
                right_eye_top = face_landmarks.landmark[386].y
                right_eye_bottom = face_landmarks.landmark[374].y

                # Calculate vertical gap (Blink/Gaze detection)
                left_eye_gap = left_eye_bottom - left_eye_top
                right_eye_gap = right_eye_bottom - right_eye_top
                
                # If the gap is very small, the eyes are closed or looking significantly down
                eyes_open = left_eye_gap > 0.015 and right_eye_gap > 0.015

                yaw = nose_x - eye_center_x
                pitch = chin_y - nose_y

                # Classification Rules [cite: 70, 71, 72]
                # CALIBRATED Classification Rules
                # Straight ahead should be between ~40 and ~75 for pitch
                # Yaw should be close to 0
                
                is_yaw_straight = -35 < abs(yaw) < 35
                is_pitch_straight = 90 < pitch < 115  # Adjusted for your camera angle

                if is_yaw_straight and is_pitch_straight and eyes_open:
                    status, color = "Attentive", (0, 255, 0)
                    frame_attentive = True
                else:
                    status, color = "Distracted", (0, 0, 255)
                    frame_attentive = False

                # Draw Mesh [cite: 103]
                mp_drawing.draw_landmarks(frame, face_landmarks, mp_face_mesh.FACEMESH_TESSELATION,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=1))

        # Metrics 
        total_frames += 1
        if frame_attentive: 
            attentive_frames += 1
        
        attention_percentage = round((attentive_frames / total_frames) * 100, 2)
        
        # Log data for every frame to ensure CSV has content
        attention_log.append({
            "time_sec": round(time.time() - start_time, 2),
            "frame_attentive": int(frame_attentive),
            "attention_percentage": attention_percentage
        })

        # FPS Calculation
        current_time = time.time()
        fps = int(1 / (current_time - prev_time)) if prev_time > 0 else 0
        prev_time = current_time

        # =========================
        # UI PANEL - WITH LIVE DATA
        # =========================
        # Draw background box (slightly wider to fit new data)
        cv2.rectangle(frame, (0, 0), (320, 190), (0, 0, 0), -1)

        # Show Attention Metrics 
        cv2.putText(frame, f"Attention: {attention_percentage}%", (10, 35), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv2.putText(frame, f"Status: {status}", (10, 70), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        # Show Live Head Pose Parameters [cite: 66]
        # Yaw: Negative = Left, Positive = Right
        # Pitch: High value = Looking Down
        cv2.putText(frame, f"Yaw: {int(yaw)}", (10, 105), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(frame, f"Pitch: {int(pitch)}", (10, 135), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

        # Show FPS
        cv2.putText(frame, f"FPS: {fps}", (10, 170), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)

        cv2.imshow("Classroom Attention Monitoring - Live Demo", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

finally:
    cap.release()
    cv2.destroyAllWindows()
    
    # Save to CSV only if we actually collected data
    if attention_log:
        df = pd.DataFrame(attention_log)
        df.to_csv("attention_data.csv", index=False)
        print("✅ Data saved to attention_data.csv")
    
    print("✅ Session ended.")