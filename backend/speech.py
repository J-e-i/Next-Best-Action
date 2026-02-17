import speech_recognition as sr
import threading
import time

class SpeechTranscriber:
    def __init__(self):
        print("Initializing Google Speech Recognition...")
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.transcript = ""
        self.running = False
        self.stop_listening = None

    def callback(self, recognizer, audio):
        """Callback for background listening."""
        try:
            # Use Google Web Speech API (default key)
            # For hackathon, this is the easiest zero-config high-quality option.
            text = recognizer.recognize_google(audio)
            print(f"Recognized: {text}")
            self.transcript = text
        except sr.UnknownValueError:
            # excessive noise or silence, ignore
            pass
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")

    def start(self):
        """Start the microphone recording in background."""
        if self.running:
            return
            
        print("Calibrating microphone for ambient noise...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        
        # dynamic_energy_threshold=True is default, but explicit helps
        self.recognizer.dynamic_energy_threshold = True
        
        # Starts a background thread
        self.stop_listening = self.recognizer.listen_in_background(self.microphone, self.callback, phrase_time_limit=5)
        self.running = True
        print("Speech transcription started (Google API).")

    def stop(self):
        if self.stop_listening:
            self.stop_listening(wait_for_stop=False)
        self.running = False

    def get_transcript(self):
        return self.transcript

if __name__ == "__main__":
    transcriber = SpeechTranscriber()
    transcriber.start()
    try:
        while True:
            t = transcriber.get_transcript()
            if t:
                print(f"Latest: {t}")
            time.sleep(1)
    except KeyboardInterrupt:
        transcriber.stop()
