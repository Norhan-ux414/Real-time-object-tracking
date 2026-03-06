import cv2

camera = cv2.VideoCapture(0)

selected_box = None
object_tracker = cv2.TrackerCSRT_create()
is_tracking = False

status_msg = "Press S to select object"
frame_idx = 0

while True:
    ret, frame = camera.read()
    if not ret:
        break

    frame_idx += 1

    if is_tracking:
        success, box = object_tracker.update(frame)

        if success:
            x, y, w, h = [int(v) for v in box]
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            status_msg = "Tracking"
        else:
            status_msg = "Lost"

    cv2.putText(frame, f"Frame: {frame_idx}", (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.putText(frame, f"Status: {status_msg}", (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.putText(frame, "S: select | R: reset | Q: quit", (20, 90),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Tracking", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        is_tracking = False
        selected_box = None
        object_tracker = cv2.TrackerCSRT_create()
        status_msg = "Selecting..."

        box = cv2.selectROI("Select Object", frame, fromCenter=False, showCrosshair=True)
        cv2.destroyWindow("Select Object")

        if box[2] == 0 or box[3] == 0:
            status_msg = "Selection cancelled - Press S to select object"
            selected_box = None
            is_tracking = False
        else:
            selected_box = box
            object_tracker.init(frame, selected_box)
            is_tracking = True
            status_msg = "Tracking"

    if key == ord('r'):
        selected_box = None
        is_tracking = False
        object_tracker = cv2.TrackerCSRT_create()
        status_msg = "Press S to select object"

    if key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()