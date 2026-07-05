import cv2
import os
import time


def capture_frames(
    folder_name="webcam_captures",
    num_frames=100,
    delay_seconds=0.5
):



    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        print(f"Created directory: {folder_name}")


    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print(f"\nCapturing {num_frames} images...")
    print("Press 'Q' to quit early.\n")

    count = 0
    last_capture_time = time.time()

    while count < num_frames:

        ret, frame = cap.read()

        if not ret:
            print("Failed to read frame.")
            break

 

        frame = cv2.flip(frame, 1)

        x1, y1 = 300, 100
        x2, y2 = 550, 350

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )


        roi = frame[y1:y2, x1:x2]


        cv2.putText(
            frame,
            f"Captured: {count}/{num_frames}",
            (10, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )


        cv2.imshow("Gesture Capture", frame)



        current_time = time.time()

        if current_time - last_capture_time >= delay_seconds:

            filename = os.path.join(
                folder_name,
                f"frame_{count}.jpg"
            )

            cv2.imwrite(filename, roi)

            print(f"Saved: {filename}")

            count += 1

            last_capture_time = current_time


        key = cv2.waitKey(1)

        if key == ord('q'):
            print("Capture stopped by user.")
            break



    cap.release()
    cv2.destroyAllWindows()

    print("\nCapture completed.")


if __name__ == "__main__":

    target_folder = (
        r"C:\Users\kevin\Desktop\luminar\Deep Learning"
        r"\face_gestures recognition\Gestures\hello"
    )

    capture_frames(
        folder_name=target_folder,
        num_frames=600,
        delay_seconds=0.25
    )