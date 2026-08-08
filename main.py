import cv2
import mediapipe as mp
import math
import time
import winsound

print("OpenCV Version:", cv2.__version__)
print("MediaPipe Version:", mp.__version__)

# -----------------------------
# Alarm settings
# -----------------------------

ALARM_FILE = "alarm.wav"
alarm_playing = False


def start_alarm():
    global alarm_playing

    if not alarm_playing:
        winsound.PlaySound(
            ALARM_FILE,
            winsound.SND_FILENAME |
            winsound.SND_LOOP |
            winsound.SND_ASYNC
        )
        alarm_playing = True


def stop_alarm():
    global alarm_playing

    if alarm_playing:
        winsound.PlaySound(
            None,
            winsound.SND_PURGE
        )
        alarm_playing = False


# -----------------------------
# Initialize MediaPipe
# -----------------------------

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

mp_drawing = mp.solutions.drawing_utils


# -----------------------------
# Distance calculation
# -----------------------------

def distance(point1, point2):
    return math.sqrt(
        (point1.x - point2.x) ** 2 +
        (point1.y - point2.y) ** 2
    )


# -----------------------------
# EAR calculation
# -----------------------------

def calculate_ear(landmarks, eye_points):

    horizontal = distance(
        landmarks[eye_points[0]],
        landmarks[eye_points[1]]
    )

    vertical = distance(
        landmarks[eye_points[2]],
        landmarks[eye_points[3]]
    )

    return vertical / horizontal


# -----------------------------
# Eye landmarks
# -----------------------------

LEFT_EYE = [33, 133, 159, 145]
RIGHT_EYE = [362, 263, 386, 374]


# -----------------------------
# Settings
# -----------------------------

EAR_THRESHOLD = 0.22
DROWSINESS_TIME = 3.0

eyes_closed_start = None


# -----------------------------
# Open camera
# -----------------------------

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not open webcam.")
    exit()


# -----------------------------
# Main loop
# -----------------------------

while True:

    success, frame = camera.read()

    if not success:
        print("Failed to capture frame.")
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    results = face_mesh.process(rgb)


    # -----------------------------
    # Face detected
    # -----------------------------

    if results.multi_face_landmarks:

        for face_landmarks in results.multi_face_landmarks:

            landmarks = face_landmarks.landmark

            # Calculate EAR

            left_ear = calculate_ear(
                landmarks,
                LEFT_EYE
            )

            right_ear = calculate_ear(
                landmarks,
                RIGHT_EYE
            )

            ear = (left_ear + right_ear) / 2


            # -----------------------------
            # Eyes closed
            # -----------------------------

            if ear < EAR_THRESHOLD:

                status = "EYES CLOSED"
                status_color = (0, 0, 255)

                if eyes_closed_start is None:
                    eyes_closed_start = time.time()

                closed_time = time.time() - eyes_closed_start

                cv2.putText(
                    frame,
                    f"Closed: {closed_time:.1f}s",
                    (20, 120),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )


                # -----------------------------
                # Drowsiness detected
                # -----------------------------

                if closed_time >= DROWSINESS_TIME:

                    cv2.putText(
                        frame,
                        "DROWSINESS DETECTED!",
                        (20, 160),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.9,
                        (0, 0, 255),
                        3
                    )

                    start_alarm()


            # -----------------------------
            # Eyes open
            # -----------------------------

            else:

                status = "EYES OPEN"
                status_color = (0, 255, 0)

                eyes_closed_start = None

                stop_alarm()


            # -----------------------------
            # Display EAR
            # -----------------------------

            cv2.putText(
                frame,
                f"EAR: {ear:.2f}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )


            # -----------------------------
            # Display eye status
            # -----------------------------

            cv2.putText(
                frame,
                status,
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                status_color,
                2
            )


            # -----------------------------
            # Draw face mesh
            # -----------------------------

            mp_drawing.draw_landmarks(
                frame,
                face_landmarks,
                mp_face_mesh.FACEMESH_TESSELATION
            )


            # -----------------------------
            # Draw eye points
            # -----------------------------

            eye_points = [
                33, 133, 159, 145,
                362, 263, 386, 374
            ]

            for point in eye_points:

                x = int(
                    landmarks[point].x * w
                )

                y = int(
                    landmarks[point].y * h
                )

                cv2.circle(
                    frame,
                    (x, y),
                    4,
                    (0, 0, 255),
                    -1
                )


    # -----------------------------
    # No face detected
    # -----------------------------

    else:

        eyes_closed_start = None

        stop_alarm()

        cv2.putText(
            frame,
            "NO FACE DETECTED",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )


    # -----------------------------
    # Show camera
    # -----------------------------

    cv2.imshow(
        "Driver Drowsiness Detection",
        frame
    )


    # -----------------------------
    # ESC to exit
    # -----------------------------

    key = cv2.waitKey(1) & 0xFF

    if key == 27:
        break


# -----------------------------
# Cleanup
# -----------------------------

stop_alarm()

camera.release()

cv2.destroyAllWindows()