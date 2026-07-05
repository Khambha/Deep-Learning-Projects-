import cv2
import os
import numpy as np
import face_recognition as fr
import mediapipe as mp

from tensorflow.keras.models import load_model


# ==========================================
# LOAD DEEP LEARNING GESTURE MODEL
# ==========================================
gesture_model = load_model("gesture_model.keras")


# ==========================================
# LOAD AUTHORIZED FACE IMAGES
# ==========================================
path = "Images"

images = []
classNames = []

myList = os.listdir(path)

for imgName in myList:

    imgPath = os.path.join(path, imgName)

    currentImg = cv2.imread(imgPath)

    if currentImg is not None:

        images.append(currentImg)

        classNames.append(
            os.path.splitext(imgName)[0]
        )


# ==========================================
# ENCODE FACES
# ==========================================
def encode_faces(images):

    encodeList = []

    for img in images:

        img = cv2.cvtColor(
            img,
            cv2.COLOR_BGR2RGB
        )

        faces = fr.face_locations(img)

        encodings = fr.face_encodings(
            img,
            faces
        )

        if len(encodings) > 0:

            encodeList.append(
                encodings[0]
            )

    return encodeList


knownEncodings = encode_faces(images)

print("Authorized faces loaded successfully")


# ==========================================
# MEDIAPIPE HAND DETECTOR
# ==========================================
mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils


# ==========================================
# GESTURE LABELS
# ==========================================
gesture_names = {

    0: "fist",
    1: "hello",
    2: "L",
    3: "rock",
    4: "thumbs up",
    5: "victory"

}


# ==========================================
# START CAMERA
# ==========================================
cap = cv2.VideoCapture(0)


while True:

    success, frame = cap.read()

    if not success:
        break


    # ======================================
    # FACE RECOGNITION
    # ======================================
    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    face_locations = fr.face_locations(
        rgb_frame
    )

    face_encodings = fr.face_encodings(
        rgb_frame,
        face_locations
    )


    authorized_user = False
    current_user = "Unknown"


    for face_encoding, face_location in zip(
        face_encodings,
        face_locations
    ):

        matches = fr.compare_faces(
            knownEncodings,
            face_encoding
        )

        face_distances = fr.face_distance(
            knownEncodings,
            face_encoding
        )


        if len(face_distances) == 0:
            continue


        match_index = np.argmin(
            face_distances
        )

        top, right, bottom, left = face_location


        # ==================================
        # AUTHORIZED USER
        # ==================================
        if (
            matches[match_index]
            and face_distances[match_index] < 0.5
        ):

            authorized_user = True

            current_user = classNames[
                match_index
            ]

            cv2.rectangle(
                frame,
                (left, top),
                (right, bottom),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Authorized: {current_user}",
                (left, top - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        else:

            cv2.rectangle(
                frame,
                (left, top),
                (right, bottom),
                (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                "Unauthorized",
                (left, top - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )


    # ======================================
    # ONLY AUTHORIZED USERS
    # CAN USE GESTURES
    # ======================================
    if authorized_user:

        results = hands.process(
            rgb_frame
        )

        if results.multi_hand_landmarks:

            for hand_landmarks in results.multi_hand_landmarks:

                h, w, c = frame.shape

                x_list = []
                y_list = []


                # ==============================
                # GET HAND COORDINATES
                # ==============================
                for lm in hand_landmarks.landmark:

                    x = int(lm.x * w)
                    y = int(lm.y * h)

                    x_list.append(x)
                    y_list.append(y)


                # ==============================
                # HAND BOUNDING BOX
                # ==============================
                x_min = max(min(x_list) - 20, 0)
                x_max = min(max(x_list) + 20, w)

                y_min = max(min(y_list) - 20, 0)
                y_max = min(max(y_list) + 20, h)


                # ==============================
                # DRAW BOX
                # ==============================
                cv2.rectangle(
                    frame,
                    (x_min, y_min),
                    (x_max, y_max),
                    (255, 0, 0),
                    2
                )


                # ==============================
                # DRAW LANDMARKS
                # ==============================
                mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )


                # ==============================
                # CROP HAND IMAGE
                # ==============================
                hand_img = frame[
                    y_min:y_max,
                    x_min:x_max
                ]


                if hand_img.size == 0:
                    continue


                # ==============================
                # PREPROCESS IMAGE
                # ==============================
                hand_img = cv2.resize(
                    hand_img,
                    (244, 244)
                )

                hand_img = cv2.cvtColor(
                    hand_img,
                    cv2.COLOR_BGR2RGB
                )

                hand_img = hand_img / 255.0

                hand_img = np.expand_dims(
                    hand_img,
                    axis=0
                )


                # ==============================
                # GESTURE PREDICTION
                # ==============================
                prediction = gesture_model.predict(
                    hand_img,
                    verbose=0
                )

                predicted_class = np.argmax(
                    prediction
                )

                gesture_name = gesture_names.get(
                    predicted_class,
                    str(predicted_class)
                )


                # ==============================
                # DISPLAY GESTURE
                # ==============================
                cv2.putText(
                    frame,
                    f"Gesture: {gesture_name}",
                    (x_min, y_min - 20),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255, 0, 0),
                    2
                )

    else:

        cv2.putText(
            frame,
            "Gesture Access Denied",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            3
        )


    # ======================================
    # SHOW OUTPUT
    # ======================================
    cv2.imshow(
        "Face + Gesture Authentication",
        frame
    )


    # ======================================
    # PRESS Q TO EXIT
    # ======================================
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()

cv2.destroyAllWindows()