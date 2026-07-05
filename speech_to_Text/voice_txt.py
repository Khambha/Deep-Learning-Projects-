import speech_recognition as sr

def speechText():
    r=sr.Recognizer()
    mic=sr.Microphone()
    while True:
        with mic as source:
            print("Speak peasent")
            audio = r.listen(source)
            try:
                text = r.recognize_google(audio)
                print(text)
            except:
                print("Not audible. Try Again")
speechText()
