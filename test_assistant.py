import unittest
import os
from unittest.mock import patch, MagicMock
from assistant import ElectionAssistant

class TestElectionAssistant(unittest.TestCase):

    @patch.dict(os.environ, {"GEMINI_API_KEY": "fake_test_key"})
    @patch('assistant.genai.configure')
    @patch('assistant.genai.GenerativeModel')
    def test_build_prompt_context_handling(self, mock_model, mock_configure):
        # Initialize assistant with mocked genai
        assistant = ElectionAssistant()
        
        # Test profile and query
        voter_profile = {
            "state": "New York",
            "needs_accessibility_accommodation": True,
            "language_preference": "Spanish"
        }
        query = "Where do I vote?"
        
        # Build prompt
        prompt = assistant._build_prompt(voter_profile, query)
        
        # Assertions to ensure context handling logic includes the relevant details
        self.assertIn("New York", prompt)
        self.assertIn("Needs Accessibility Accommodation: True", prompt)
        self.assertIn("Language Preference: Spanish", prompt)
        self.assertIn("Where do I vote?", prompt)
        self.assertIn("accessible explanations", prompt)
        
        # Ensure configuration was called with the key from environment
        mock_configure.assert_called_once_with(api_key="fake_test_key")

    @patch.dict(os.environ, clear=True)
    def test_missing_api_key_raises_error(self):
        with self.assertRaises(ValueError):
            ElectionAssistant()

if __name__ == '__main__':
    unittest.main()
