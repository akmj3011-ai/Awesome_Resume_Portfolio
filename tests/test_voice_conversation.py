import unittest
from unittest.mock import patch
import speech_recognition as sr
from src.vibe_coding_agent import voice_conversation

class TestVoiceConversation(unittest.TestCase):

    @patch('src.vibe_coding_agent.voice_conversation.sr.Microphone')
    @patch('src.vibe_coding_agent.voice_conversation.sr.Recognizer')
    def test_recognize_speech_from_mic_success(self, mock_recognizer, mock_microphone):
        """Test successful speech recognition."""
        # Arrange
        mock_recognizer_instance = mock_recognizer.return_value
        mock_recognizer_instance.listen.return_value = "fake audio data"
        mock_recognizer_instance.recognize_google.return_value = "hello world"

        # Act
        result = voice_conversation.recognize_speech_from_mic()

        # Assert
        self.assertEqual(result, "hello world")
        mock_microphone.assert_called_once()
        mock_recognizer_instance.adjust_for_ambient_noise.assert_called_once()
        mock_recognizer_instance.listen.assert_called_once()
        mock_recognizer_instance.recognize_google.assert_called_once_with("fake audio data")

    @patch('src.vibe_coding_agent.voice_conversation.sr.Microphone')
    @patch('src.vibe_coding_agent.voice_conversation.sr.Recognizer')
    def test_recognize_speech_from_mic_api_error(self, mock_recognizer, mock_microphone):
        """Test handling of an API error."""
        # Arrange
        mock_recognizer_instance = mock_recognizer.return_value
        mock_recognizer_instance.listen.return_value = "fake audio data"
        mock_recognizer_instance.recognize_google.side_effect = sr.RequestError("API error")

        # Act
        result = voice_conversation.recognize_speech_from_mic()

        # Assert
        self.assertEqual(result, "API unavailable. Please check your internet connection.")

    @patch('src.vibe_coding_agent.voice_conversation.sr.Microphone')
    @patch('src.vibe_coding_agent.voice_conversation.sr.Recognizer')
    def test_recognize_speech_from_mic_unintelligible(self, mock_recognizer, mock_microphone):
        """Test handling of unintelligible speech."""
        # Arrange
        mock_recognizer_instance = mock_recognizer.return_value
        mock_recognizer_instance.listen.return_value = "fake audio data"
        mock_recognizer_instance.recognize_google.side_effect = sr.UnknownValueError()

        # Act
        result = voice_conversation.recognize_speech_from_mic()

        # Assert
        self.assertEqual(result, "Unable to recognize speech.")

    @patch('src.vibe_coding_agent.voice_conversation.sr.Microphone', side_effect=AttributeError("No microphone found"))
    @patch('src.vibe_coding_agent.voice_conversation.sr.Recognizer')
    def test_recognize_speech_from_mic_no_mic(self, mock_recognizer, mock_microphone):
        """Test handling of a missing microphone."""
        # Act
        result = voice_conversation.recognize_speech_from_mic()

        # Assert
        self.assertEqual(result, "Microphone not found. Please ensure a microphone is connected and configured.")
        mock_recognizer.assert_called_once()
        mock_microphone.assert_called_once()

if __name__ == '__main__':
    unittest.main()
