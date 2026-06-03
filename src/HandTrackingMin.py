import cv2
import time
import math
import os

import mediapipe as mp
from mediapipe.tasks.python import vision
from mediapipe.tasks.python import BaseOptions


# =========================
# 1. MODEL PATH (IMPORTANT)
# =========================
model_path = "../models/hand_landmarker.task"


# =========================
# 2. CREATE MEDIAPIPE TASK
# =========================
options = vision.HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1
)

landmarker = vision.HandLandmarker.create_from_options(options)


# =========================
# 3. OPEN CAMERA
# =========================
cap = cv2.VideoCapture(0)
prev_volume = 50
pTime = 0
fps_avg = 0
alpha = 0.1   # smoothing factor (lower = smoother)

target_fps = 30
frame_time = 1 / target_fps

if not cap.isOpened():
    print("Camera not opening")
    exit()

last_sent_volume = -1
# =========================
# 4. MAIN LOOP
# =========================

while True:
    frame_start = time.time()
    success, frame = cap.read()
    if not success:
        print("Failed to read frame")
        break

    # Flip for mirror view (optional but nicer)
    frame = cv2.flip(frame, 1)

    # Convert to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # MediaPipe Image object
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    # Timestamp required for VIDEO mode
    timestamp_ms = int(time.time() * 1000)

    # =========================
    # 5. HAND DETECTION
    # =========================
    results = landmarker.detect_for_video(mp_image, timestamp_ms)

    if results.hand_landmarks:

        hand = results.hand_landmarks[0]
        points = []
        h, w, _ = frame.shape
        for landmark in hand:
            cx, cy = int(landmark.x * w), int(landmark.y * h)
            points.append((cx, cy))
            cv2.circle(frame, (cx, cy), 5, (0, 255, 0), -1)
        connections = [
            (0, 1), (1, 2), (2, 3), (3, 4),
            (0, 5), (5, 6), (6, 7), (7, 8),
            (0, 9), (9, 10), (10, 11), (11, 12),
            (0, 13), (13, 14), (14, 15), (15, 16),
            (0, 17), (17, 18), (18, 19), (19, 20),
            (5, 9),(9, 13), (13, 17)

        ]

        for start, end in connections:
            cv2.line(frame, points[start], points[end], (255, 0, 0), 2)


        # Get thumb + index tips
        x1, y1 = hand[4].x, hand[4].y  # thumb tip
        x2, y2 = hand[8].x, hand[8].y  # index tip

        h, w, _ = frame.shape

        # Convert to pixel coordinates
        x1, y1 = int(x1 * w), int(y1 * h)
        x2, y2 = int(x2 * w), int(y2 * h)

        # Draw line between them
        cv2.line(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)

        # Draw circles on fingertips (optional but good)
        cv2.circle(frame, (x1, y1), 10, (0, 255, 0), -1)
        cv2.circle(frame, (x2, y2), 10, (0, 255, 0), -1)

        cv2.line(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
        # Midpoint between thumb and index
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        # Draw center circle
        cv2.circle(frame, (cx, cy), 10, (255, 255, 0), -1)
        # Distance between fingers
        distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

        # Normalize range (tune if needed)
        min_dist = 20
        max_dist = 200

        distance = max(min_dist, min(max_dist, distance))

        volume = int((distance - min_dist) / (max_dist - min_dist) * 100)
        volume = max(0, min(100, volume))

        # smooth volume
        volume = int(prev_volume * 0.7 + volume * 0.3)
        if abs(volume - last_sent_volume) >= 2:
            os.system(f"osascript -e 'set volume output volume {volume}'")
            last_sent_volume = volume
        prev_volume = volume

        # draw background bar
        cv2.rectangle(frame, (50, 150), (80, 400), (50, 50, 50), 2)

        # animated bar height
        bar_height = int((volume / 100) * 250)

        cv2.rectangle(
            frame,
            (50, 400 - bar_height),
            (80, 400),
            (0, 255, 0),
            -1
        )



        # ---- your processing happens BEFORE this ----
        # (hand tracking, drawing, volume, etc.)

        # ---- LIMIT TO 30 FPS ----
        frame_time = 1 / 30
        processing_time = time.time() - frame_start
        #start → process → measure → sleep → next frame
        if processing_time < frame_time:
            time.sleep(frame_time - processing_time)
        # volume text
        cv2.putText(
            frame,
            f"Volume: {volume}%",
            (100, 200),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 255),
            2
        )

        print("Distance:", int(distance), "Volume:", volume)
        # ---- FPS CALC ----
    fps = 1 / max(frame_start - pTime, 1e-6) if pTime != 0 else 0
    pTime = frame_start
    fps_avg = fps_avg * 0.9 + fps * 0.1

    cv2.putText(
        frame,
        f"FPS: {int(fps_avg)}",
        (100, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )


    # =========================
    # 6. SHOW CAMERA
    # =========================
    cv2.imshow("Volume Hand Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# =========================
# 7. CLEANUP
# =========================
cap.release()
cv2.destroyAllWindows()