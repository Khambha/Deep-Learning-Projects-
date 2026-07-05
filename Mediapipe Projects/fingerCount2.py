import cv2
import mediapipe as mp

mphands = mp.solutions.hands
mpdrawing = mp.solutions.drawing_utils

# 1. Explicitly allow up to 2 hands
hand = mphands.Hands(max_num_hands=2)
video = cv2.VideoCapture(0)

while True:
    suc, img = video.read()
    if not suc:
        break
        
    img = cv2.flip(img, 1)
    img1 = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hand.process(img1)
    
    tipids = [4, 8, 12, 16, 20]
    total_fingers = 0  # Track total across both hands
    
    if result.multi_hand_landmarks:
        # Zip landmarks and handedness to accurately determine left/right for the thumb
        for landmarks, handedness in zip(result.multi_hand_landmarks, result.multi_handedness):
            lmlst = []
            hand_type = handedness.classification[0].label  # "Left" or "Right"
            
            for id, landmark in enumerate(landmarks.landmark):
                lmlst.append([id, landmark.x, landmark.y])
            
            if len(lmlst) == 21:
                fingerList = []
                
                # Thumb Logic (Uses handedness instead of coordinate comparisons)
                if hand_type == "Right":
                    if lmlst[tipids[0]][1] < lmlst[tipids[0] - 1][1]:
                        fingerList.append(1)
                    else:
                        fingerList.append(0)
                else:  # Left Hand
                    if lmlst[tipids[0]][1] > lmlst[tipids[0] - 1][1]:
                        fingerList.append(1)
                    else:
                        fingerList.append(0)
                
                # Four Fingers Logic
                for i in range(1, 5):
                    if lmlst[tipids[i]][2] > lmlst[tipids[i] - 2][2]:
                        fingerList.append(0)
                    else:
                        fingerList.append(1)       
                
                # Accumulate the count from this hand
                total_fingers += fingerList.count(1)
                
            mpdrawing.draw_landmarks(img, landmarks, mphands.HAND_CONNECTIONS, mpdrawing.DrawingSpec((255, 0, 0), 10))
    
    # 2. Display the grand total outside the hand loop
    cv2.putText(img, str(total_fingers), (50, 100), cv2.FONT_HERSHEY_COMPLEX, 3, (0, 255, 0), 3)
    
    cv2.imshow("webCam", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
