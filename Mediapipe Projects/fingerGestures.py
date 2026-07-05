import cv2
import mediapipe as mp
mphands = mp.solutions.hands
mpdrawing = mp.solutions.drawing_utils
hand = mphands.Hands(max_num_hands=2)
video = cv2.VideoCapture(0)
while True:
    suc,img=video.read()
    img=cv2.flip(img,1)
    img1=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    result=hand.process(img1)
    tipids=[4,8,12,16,20]
    lmlst=[]
    if result.multi_hand_landmarks:
        for landmarks in result.multi_hand_landmarks:
            for id,landmark in enumerate(landmarks.landmark):
                #print(id,landmark)
                lmlst.append([id,landmark.x,landmark.y])
            #print(lmlst)
            if len(lmlst)==21:
                fingerList=[]
                for i in range(5):
                    if i==0:
                        if lmlst[20][1]<lmlst[8][1]:
                            if lmlst[tipids[i]][1] < lmlst[tipids[i]-1][1]:
                                fingerList.append(0)
                            else :
                                fingerList.append(1)
                        else:
                            if lmlst[tipids[i]][1] > lmlst[tipids[i]-1][1]:
                                fingerList.append(0)
                            else:
                                fingerList.append(1)
                    else:
                        if lmlst[tipids[i]][2]>lmlst[tipids[i]-2][2]:
                            fingerList.append(0)
                        else:
                            fingerList.append(1)   
                if fingerList==[0,1,1,0,0]:
                    cv2.putText(img,"Victory",(50,100),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),3)  
                elif fingerList==[0,1,0,0,0]:
                    cv2.putText(img,"Up to the sky",(50,100),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),3)  
                elif fingerList==[1,1,1,1,1]:
                    cv2.putText(img,"HI",(50,100),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),3)      
                elif fingerList==[0,0,0,0,0]:
                    cv2.putText(img,"Rock",(50,100),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),3)  
                elif fingerList==[0,1,0,0,1]:
                    cv2.putText(img,"Rock",(50,100),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),3)  
                elif fingerList==[1,1,0,0,0]:
                    cv2.putText(img,"L",(50,100),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),3)  
                print(fingerList.count(1))
                #output = str(fingerList.count(1))
                #cv2.putText(img,output,(50, 100), cv2.FONT_HERSHEY_COMPLEX, 3, (0, 255, 0), 3)
                
            mpdrawing.draw_landmarks(img,landmarks,mphands.HAND_CONNECTIONS,mpdrawing.DrawingSpec((255,0,0),10))
    cv2.imshow("webCam",img)
    if cv2.waitKey(1) & 0XFF==ord('q'):
        break
video.release()
cv2.destroyAllWindows()
