from ultralytics import YOLO
import cv2
import time
from collections import deque

# =========================================================
# LOAD MODEL
# =========================================================

model = YOLO("yolov8n.pt")

# =========================================================
# CAMERA
# =========================================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():

    print("Cannot Access Webcam")

    exit()

# =========================================================
# SCREEN
# =========================================================

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

# =========================================================
# QUEUE REGION
# =========================================================

QUEUE_X1 = 100
QUEUE_Y1 = 170

QUEUE_X2 = 1180
QUEUE_Y2 = 680

# =========================================================
# ENTRY LINE
# =========================================================

ENTRY_LINE_Y = 450

# =========================================================
# VARIABLES
# =========================================================

entry_count = 0

queue_count = 0

counted_ids = set()

track_history = {}

queue_history = deque(maxlen=30)

start_time = time.time()

# =========================================================
# FULLSCREEN WINDOW
# =========================================================

cv2.namedWindow(
    "Smart Queue Analytics Dashboard",
    cv2.WINDOW_NORMAL
)

cv2.setWindowProperty(
    "Smart Queue Analytics Dashboard",
    cv2.WND_PROP_FULLSCREEN,
    cv2.WINDOW_FULLSCREEN
)

# =========================================================
# MAIN LOOP
# =========================================================

while True:

    ret, frame = cap.read()

    if not ret:

        break

    frame = cv2.resize(

        frame,

        (
            SCREEN_WIDTH,
            SCREEN_HEIGHT
        )

    )

    current_time = time.time()

    queue_count = 0

    # =====================================================
    # YOLO TRACKING
    # =====================================================

    results = model.track(

        frame,

        persist=True,

        conf=0.45,

        tracker="bytetrack.yaml",

        verbose=False

    )

    # =====================================================
    # QUEUE REGION
    # =====================================================

    cv2.rectangle(

        frame,

        (
            QUEUE_X1,
            QUEUE_Y1
        ),

        (
            QUEUE_X2,
            QUEUE_Y2
        ),

        (255, 140, 0),

        2

    )
    
    cv2.putText(
    frame,
    "QUEUE ZONE",
    (QUEUE_X1 + 10, QUEUE_Y1 - 10),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.6,
    (255, 180, 0),
    2
  )

    # =====================================================
    # ENTRY LINE
    # =====================================================

    cv2.line(

        frame,

        (
            QUEUE_X1,
            ENTRY_LINE_Y
        ),

        (
            QUEUE_X2,
            ENTRY_LINE_Y
        ),

        (0, 0, 255),

        2

    )

    cv2.putText(
    frame,
    "ENTRY LINE",
    (QUEUE_X1 + 10, ENTRY_LINE_Y - 10),
    cv2.FONT_HERSHEY_SIMPLEX,
    0.6,
    (0, 0, 255),
    2
  )
    
    # =====================================================
    # DETECTIONS
    # =====================================================

    for result in results:

        if result.boxes is None:

            continue

        for box in result.boxes:

            cls = int(box.cls[0])

            if cls != 0:

                continue

            x1, y1, x2, y2 = map(

                int,

                box.xyxy[0]

            )

            track_id = -1

            if box.id is not None:

                track_id = int(
                    box.id[0]
                )

            center_x = int(
                (x1 + x2) / 2
            )

            center_y = int(
                (y1 + y2) / 2
            )

            inside_queue = (

                QUEUE_X1 < center_x < QUEUE_X2

                and

                QUEUE_Y1 < center_y < QUEUE_Y2

            )

            if inside_queue:

                queue_count += 1

                cv2.rectangle(

                    frame,

                    (x1, y1),

                    (x2, y2),

                    (0, 255, 0),

                    2

                )

                cv2.putText(

                    frame,

                    f"ID:{track_id}",

                    (x1, y1 - 10),

                    cv2.FONT_HERSHEY_SIMPLEX,

                    0.5,

                    (0, 255, 0),

                    2

                )

            # =================================================
            # ENTRY COUNTING
            # =================================================

            if track_id != -1:

                if track_id in track_history:

                    previous_y = track_history[
                        track_id
                    ]

                    if (

                        previous_y < ENTRY_LINE_Y

                        and

                        center_y >= ENTRY_LINE_Y

                        and

                        track_id not in counted_ids

                    ):

                        counted_ids.add(
                            track_id
                        )

                        entry_count += 1

                track_history[
                    track_id
                ] = center_y

    # =====================================================
    # FLOW RATE
    # =====================================================

    elapsed_time = (

        current_time -

        start_time

    )

    if elapsed_time > 0:

        flow_rate = round(

            (
                entry_count /
                elapsed_time
            ) * 60,

            1

        )

    else:

        flow_rate = 0

    # =====================================================
    # QUEUE HISTORY
    # =====================================================

    queue_history.append(
        queue_count
    )

    # =====================================================
    # PROCESSING RATE
    # =====================================================

    processing_rate = 0

    if len(queue_history) > 10:

        old_queue = queue_history[0]

        new_queue = queue_history[-1]

        reduction = (

            old_queue -

            new_queue

        )

        if reduction > 0:

            processing_rate = round(

                reduction,

                1

            )

    # =====================================================
    # WAIT TIME
    # =====================================================

    if processing_rate > 0:

        estimated_wait = round(

            queue_count /
            processing_rate,

            1

        )

    else:

        estimated_wait = queue_count

    # =====================================================
    # DENSITY
    # =====================================================

    density = "LOW"

    if queue_count > 2:

        density = "MEDIUM"

    if queue_count > 5:

        density = "HIGH"

    # =====================================================
    # RECOMMENDATION
    # =====================================================

    recommendation = "SYSTEM NORMAL"

    if estimated_wait > 3:

        recommendation = "OPEN COUNTER 2"

    if estimated_wait > 8:

        recommendation = "OPEN COUNTER 3"

    # =====================================================
    # PROFESSIONAL DASHBOARD UI
    # =====================================================

    # =====================================================
    # CCTV HEADER
    # =====================================================

    cv2.rectangle(
        frame,
        (0, 0),
        (SCREEN_WIDTH, 70),
        (15, 15, 25),
        -1
    )

    cv2.line(
        frame,
        (0, 70),
        (SCREEN_WIDTH, 70),
        (255, 140, 0),
        1
    )

    cv2.putText(
        frame,
        "SMART QUEUE ANALYTICS DASHBOARD",
        (20, 42),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.85,
        (255, 255, 255),
        2
    )

    cv2.putText(
        frame,
        "CCTV-01",
        (1070, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 180, 255),
        2
    )

    cv2.circle(
        frame,
        (1185, 25),
        6,
        (0, 0, 255),
        -1
    )

    cv2.putText(
        frame,
        "LIVE",
        (1200, 32),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    # =====================================================
    # ALERT
    # =====================================================

    if density == "HIGH":

        cv2.rectangle(
            frame,
            (430, 85),
            (850, 135),
            (0, 0, 255),
            -1
        )

        cv2.putText(
            frame,
            "QUEUE CONGESTION ALERT",
            (480, 118),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

    # =====================================================
    # LIVE ANALYTICS STRIP
    # =====================================================

    cv2.rectangle(
        frame,
        (0, SCREEN_HEIGHT - 55),
        (SCREEN_WIDTH, SCREEN_HEIGHT),
        (15, 15, 25),
        -1
    )

    cv2.line(
        frame,
        (0, SCREEN_HEIGHT - 55),
        (SCREEN_WIDTH, SCREEN_HEIGHT - 55),
        (255, 140, 0),
        1
    )

    analytics_text = (

        f"Queue: {queue_count}    "

        f"Entries: {entry_count}    "

        f"Flow: {flow_rate}/min    "

        f"Wait: {estimated_wait} min    "

        f"Density: {density}    "

        f"Processing: {processing_rate}/min    "

        f"{recommendation}"

    )

    cv2.putText(
        frame,
        analytics_text,
        (20, SCREEN_HEIGHT - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (0, 255, 255),
        2
    )
    # =====================================================
    # DISPLAY
    # =====================================================

    cv2.imshow(

        "Smart Queue Analytics Dashboard",

        frame

    )

    # =====================================================
    # EXIT
    # =====================================================

    if cv2.waitKey(1) & 0xFF == ord("q"):

        break

# =========================================================
# CLEANUP
# =========================================================

cap.release()

cv2.destroyAllWindows()