import os
import google.generativeai as genai

class ElectionAssistant:
    def __init__(self):
        # Pull API key securely from environment variable
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is not set.")
        genai.configure(api_key=api_key)
        # Initialize the model
        self.model = genai.GenerativeModel('gemini-3.1-flash-lite-preview')

    def answer_query(self, voter_profile: dict, query: str) -> str:
        """
        Takes a voter profile and a query, and returns an easy-to-follow,
        accessible explanation.
        """
        prompt = self._build_prompt(voter_profile, query)
        response = self.model.generate_content(prompt)
        return response.text

    def _build_prompt(self, voter_profile: dict, query: str) -> str:
        """
        Builds the prompt based on the voter's profile and their query.
        """
        # Construct the context from the profile to make the answer accessible and relevant
        context = "You are an Election Process Education Assistant. Your goal is to provide easy-to-follow, accessible explanations about the voting process.\n"
        context += "Please tailor your response based on the following voter profile:\n"
        
        for key, value in voter_profile.items():
            context += f"- {key.replace('_', ' ').title()}: {value}\n"
            
        context += f"\nVoter's question: {query}\n"
        context += "\nProvide a clear, simple, and unbiased answer."
        return context

# Example usage:
if __name__ == "__main__":
    try:
        assistant = ElectionAssistant()
        profile = {"state": "California", "voting_method": "Mail-in", "first_time_voter": True}
        question = "How do I make sure my mail-in ballot is counted?"
        print("Assistant Response:")
        print(assistant.answer_query(profile, question))
    except Exception as e:
        print(f"Error: {e}")
