from google import genai
from config import GEMINI_API_KEY


class LLM:

    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        #self.model = "gemini-3.5-flash"
        self.model = "gemini-flash-latest"
    def generate_response(self, conversation):

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=conversation
            )

            return response.text

        except Exception as e:
            return f"Error: {e}"