# Election Education Assistant - Vibe Code Challenge

## Vertical: Election Process Education

This project implements an Election Process Education Assistant using the Google Gemini API. It is designed to take a user's voter profile and a query, returning an easy-to-follow, accessible explanation.

## Evaluation Criteria

### Code Quality
The code is modular, well-documented, and follows Python best practices. It uses a class structure (`ElectionAssistant`) to encapsulate the logic, separating the prompt-building logic from the API call itself for better testability and maintainability.

### Security
The application securely handles credentials. The Gemini API key is never hardcoded; it is exclusively retrieved from the `GEMINI_API_KEY` environment variable (`os.environ.get("GEMINI_API_KEY")`). If the key is missing, the application fails fast with a descriptive error.

### Efficiency
The assistant efficiently constructs context by parsing a structured dictionary (`voter_profile`), ensuring that only relevant information is passed to the LLM to minimize prompt size while maximizing the quality of the response.

### Testing
A comprehensive test suite is provided using Python's built-in `unittest` framework. It uses `unittest.mock` to simulate environment variables and API dependencies. The core test validates the context-handling logic, proving that the voter profile and query are correctly integrated into the prompt without making real network requests.

### Accessibility
The prompt engineering specifically instructs the model to act as an "Election Process Education Assistant" and to provide "easy-to-follow, accessible explanations." By accepting a `voter_profile` that can include accessibility needs or language preferences, the responses can be dynamically tailored to the user's specific requirements.

### Google Services
The project successfully integrates Google's Generative AI (`google-generativeai`) to power the assistant's responses, utilizing the `gemini-1.5-pro-latest` model to handle complex contextual reasoning regarding election processes.
