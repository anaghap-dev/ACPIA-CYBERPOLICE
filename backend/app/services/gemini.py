import google.generativeai as genai
from app.core.config import settings

class GeminiService:
    def __init__(self):
        self.enabled = bool(settings.gemini_api_key)
        if self.enabled:
            genai.configure(api_key=settings.gemini_api_key)
            self.model = genai.GenerativeModel("gemini-1.5-flash")
        else:
            self.model = None

    async def summarize(self, prompt: str, fallback: str) -> str:
        if not self.enabled:
            return fallback
        try:
            response = self.model.generate_content(prompt)
            return response.text or fallback
        except Exception:
            return fallback

gemini_service = GeminiService()
