# main.py

from . import voice_conversation

def main():
    print("Welcome to Vibe Coding Agent!")
    transcribed_text = voice_conversation.handle_voice_input()
    print(f"You said: {transcribed_text}")

if __name__ == "__main__":
    main()
