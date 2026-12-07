import cv2
import mediapipe as mp
import numpy as np
import time
import serial

# ==========================================
# ESP32 SETUP
# ==========================================

ESP32_PORT = "/dev/cu.usbserial-0001"
ESP32_BAUD = 115200

esp32 = None

try:
    esp32 = serial.Serial(ESP32_PORT, ESP32_BAUD, timeout=1)
    time.sleep(2)
    esp32.reset_input_buffer()
    print("ESP32 connected!")
except:
    print("ESP32 not connected - Running in laptop mode")

# ==========================================
# MEDIAPIPE
# ==========================================

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# ==========================================
# EYE LANDMARKS
# ==========================================

LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]

# ==========================================
# SETTINGS
# ==========================================

EAR_THRESHOLD = 0.20
DROWSINESS_TIME = 5.0

eyes_closed_start = None
relay_activated = False

# ==========================================
# EAR FUNCTION
# ==========================================

def calculate_ear(eye):

    vertical_1 = np.linalg.norm(eye[1] - eye[5])
    vertical_2 = np.linalg.norm(eye[2] - eye[4])

    horizontal = np.linalg.norm(eye[0] - eye[3])

    ear = (vertical_1 + vertical_2) / (2.0 * horizontal)

    return ear

# ==========================================
# CAMERA
# ==========================================

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb)

    status_text = "ENGINE ON"
    buzzer_text = "BUZZER OFF"

    status_color = (0, 255, 0)

    if results.multi_face_landmarks:

        face_landmarks = results.multi_face_landmarks[0]

        h, w, _ = frame.shape

        # Get eye points
        left_eye = np.array([
            [face_landmarks.landmark[i].x * w,
             face_landmarks.landmark[i].y * h]
            for i in LEFT_EYE
        ])

        right_eye = np.array([
            [face_landmarks.landmark[i].x * w,
             face_landmarks.landmark[i].y * h]
            for i in RIGHT_EYE
        ])

        # Calculate EAR
        left_ear = calculate_ear(left_eye)
        right_ear = calculate_ear(right_eye)

        ear = (left_ear + right_ear) / 2.0

        # ==========================================
        # EYES CLOSED
        # ==========================================

        if ear < EAR_THRESHOLD:

            if eyes_closed_start is None:
                eyes_closed_start = time.time()

            elapsed = time.time() - eyes_closed_start

            # Show countdown
            cv2.putText(
                frame,
                f"Eyes Closed: {elapsed:.1f}s",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 165, 255),
                2
            )

            # ======================================
            # 5 SECOND DROWSINESS
            # ======================================

            if elapsed >= DROWSINESS_TIME:

                status_text = "ENGINE CLOSED"
                buzzer_text = "BUZZER ON"
                status_color = (0, 0, 255)

                if not relay_activated:

                    print("DROWSINESS DETECTED")
                    print("Sending D to ESP32")

                    if esp32:
                        esp32.write(b'D')
                        esp32.flush()

                    relay_activated = True

        # ==========================================
        # EYES OPEN
        # ==========================================

        else:

            eyes_closed_start = None

            status_text = "ENGINE ON"
            buzzer_text = "BUZZER OFF"
            status_color = (0, 255, 0)

            if relay_activated:

                print("Eyes opened")
                print("Sending A to ESP32")

                if esp32:
                    esp32.write(b'A')
                    esp32.flush()

                relay_activated = False

        # Display EAR
        cv2.putText(
            frame,
            f"EAR: {ear:.2f}",
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

    # ==========================================
    # LEFT SIDE STATUS PANEL
    # ==========================================

    cv2.putText(
        frame,
        buzzer_text,
        (20, 125),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        status_color,
        3
    )

    cv2.putText(
        frame,
        status_text,
        (20, 165),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        status_color,
        3
    )

    # ==========================================
    # SHOW WINDOW
    # ==========================================

    cv2.imshow("Driver Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ==========================================
# CLEANUP
# ==========================================

if esp32:

    # Make sure engine/buzzer return to normal
    esp32.write(b'A')
    esp32.flush()
    esp32.close()

cap.release()
cv2.destroyAllWindows()