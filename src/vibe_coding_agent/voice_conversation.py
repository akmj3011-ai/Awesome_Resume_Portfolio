# voice_conversation.py
import speech_recognition as sr

def recognize_speech_from_mic():
    """
    Listens for speech from the microphone and transcribes it to text.

    Returns:
        str: The transcribed text from the speech, or an error message.
    """
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Adjusting for ambient noise, please wait...")
            recognizer.adjust_for_ambient_noise(source)
            print("Listening for voice input...")
            audio = recognizer.listen(source)

        try:
            print("Recognizing speech...")
            # Use Google Web Speech API to recognize the audio
            text = recognizer.recognize_google(audio)
            print(f"Transcribed text: {text}")
            return text
        except sr.RequestError:
            # API was unreachable or unresponsive
            return "API unavailable. Please check your internet connection."
        except sr.UnknownValueError:
            # Speech was unintelligible
            return "Unable to recognize speech."
    except AttributeError:
        # Happens if no microphone is found
        return "Microphone not found. Please ensure a microphone is connected and configured."
    except Exception as e:
        return f"An unexpected error occurred: {e}"

def handle_voice_input():
    """
    This function will handle the voice input from the user.
    """
    return recognize_speech_from_mic()

def process_voice_command(command):
    """
    This function will process the voice command and execute the corresponding action.
    """
    print(f"Processing command: {command}")
