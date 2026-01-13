import speech_recognition as sr
import pyaudio

def main():
    print("Hello from speech-recognition!")
    
    init_rec = sr.Recognizer()

    print("Let's speak!! (Say 'quit' to exit)")
    while True:
        
        with sr.Microphone() as source:
            audio_data = init_rec.record(source, duration=8)

            try:
                text = init_rec.recognize_google(audio_data)
                print(f"> {text}")
            except sr.UnknownValueError:
                print("Could not understand audio")
            except sr.RequestError as e:
                print(f"Could not request results; {e}")

        if text.lower() == "quit":
            break;


if __name__ == "__main__":
    main()
