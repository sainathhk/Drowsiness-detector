import cv2
import mediapipe as mp
import numpy as np
import pygame


import time

hand_start_time = None
HOLD_TIME = 2   # seconds (you can change to 2–3)
emergency_triggered = False

cooldown_time = 3  # seconds before next trigger allowed
last_trigger_time = 0


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)

# Initialize sound
pygame.mixer.init()
alarm_sound = pygame.mixer.Sound("alarm.wav")

# Mediapipe setup
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

# Eye landmark indices (MediaPipe)
LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]

# EAR calculation
def calculate_EAR(eye):
    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])
    ear = (A + B) / (2.0 * C)
    return ear

# Thresholds
EAR_THRESHOLD = 0.25
CLOSED_FRAMES_THRESHOLD = 20

frame_counter = 0

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = face_mesh.process(rgb_frame)

    if result.multi_face_landmarks:
        for face_landmarks in result.multi_face_landmarks:

            # Get eye coordinates
            left_eye = []
            right_eye = []

            for idx in LEFT_EYE:
                x = int(face_landmarks.landmark[idx].x * w)
                y = int(face_landmarks.landmark[idx].y * h)
                left_eye.append([x, y])

            for idx in RIGHT_EYE:
                x = int(face_landmarks.landmark[idx].x * w)
                y = int(face_landmarks.landmark[idx].y * h)
                right_eye.append([x, y])

            left_eye = np.array(left_eye)
            right_eye = np.array(right_eye)

            left_ear = calculate_EAR(left_eye)
            right_ear = calculate_EAR(right_eye)

            ear = (left_ear + right_ear) / 2.0

            # Draw eyes
            cv2.polylines(frame, [left_eye], True, (0, 255, 0), 1)
            cv2.polylines(frame, [right_eye], True, (0, 255, 0), 1)

            if ear < EAR_THRESHOLD:
                frame_counter += 1

                if frame_counter >= CLOSED_FRAMES_THRESHOLD:
                    cv2.putText(frame, "DROWSINESS ALERT!", (50, 100),
                                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
                    #alarm_sound.play()
                    if not pygame.mixer.get_busy():
                        alarm_sound.play()
            else:
                frame_counter = 0
                alarm_sound.stop()

            # Display EAR
            cv2.putText(frame, f"EAR: {ear:.2f}", (30, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
    

    #rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    hand_result = hands.process(rgb_frame)

    if hand_result.multi_hand_landmarks:
        for hand_landmarks in hand_result.multi_hand_landmarks:

            # Draw hand
            mp.solutions.drawing_utils.draw_landmarks(
                frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            # Get finger tip landmarks
            tips = [4, 8, 12, 16, 20]

            fingers = []

            for tip in tips:
                y = hand_landmarks.landmark[tip].y
                base = hand_landmarks.landmark[tip - 2].y

                if y < base:
                    fingers.append(1)
                else:
                    fingers.append(0)

            # If all fingers open → emergency
            '''if sum(fingers) >= 4:
                cv2.putText(frame, "EMERGENCY ALERT!", (50, 150),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

                #print("🚨 Emergency Alert Triggered!")
                
                print("🚨 Sending alert to emergency contact...")
                print("📞 Contact: +91XXXXXXXXXX")
                print("📍 Location: Nellore (Demo)")
                alarm_sound.play()'''
            
            
            '''if sum(fingers) >= 4:

                # Start timer if not started
                if hand_start_time is None:
                    hand_start_time = time.time()

                elapsed = time.time() - hand_start_time

                # Show holding progress
                cv2.putText(frame, f"Hold: {elapsed:.1f}s", (50, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

                # Trigger only after HOLD_TIME
                if elapsed >= HOLD_TIME and not emergency_triggered:
                    cv2.putText(frame, "EMERGENCY ALERT!", (50, 150),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

                    print("🚨 Sending alert to emergency contact...")
                    print("📞 Contact: +91XXXXXXXXXX")
                    print("📍 Location: Nellore (Demo)")
                    HOLD_TIME=2

                    alarm_sound.play()
                    emergency_triggered = True

            else:
                # Reset if hand not shown
                hand_start_time = None
                emergency_triggered = False'''
            

            if sum(fingers) >= 4:

                if hand_start_time is None:
                    hand_start_time = time.time()

                elapsed = time.time() - hand_start_time

                cv2.putText(frame, f"Hold: {elapsed:.1f}s", (50, 120),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

                # Check cooldown
                if elapsed >= HOLD_TIME and (time.time() - last_trigger_time) > cooldown_time:

                    cv2.putText(frame, "EMERGENCY ALERT!", (50, 150),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

                    print("🚨 Sending alert to emergency contact...")
                    print("📞 Contact: +91XXXXXXXXXX")
                    print("📍 Location: Nellore (Demo)")

                    alarm_sound.play()

                    last_trigger_time = time.time()
                    hand_start_time = None   # reset cleanly
            else:
                hand_start_time = None


    # -------- FATIGUE DISPLAY --------
    fatigue_score = frame_counter / CLOSED_FRAMES_THRESHOLD * 100
    cv2.putText(frame, f"Fatigue: {fatigue_score:.0f}%", (30, 60),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,255), 2)

    # -------- SHOW WINDOW --------
    cv2.imshow("Driver Drowsiness Detector", frame)

    # -------- EXIT KEY --------
    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        break
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()