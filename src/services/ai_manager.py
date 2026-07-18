"""
CyberMentor AI
AI Service Manager

This class acts as the bridge between the UI and all AI providers.

The UI NEVER talks directly to Gemini, Grok, Claude, etc.

Instead it only calls:

    response = AIManager().ask(provider, message)
"""

from src.services.gemini_service import GeminiService
from src.services.grok_service import GrokService


class AIManager:
    """
    Central manager for all AI providers.
    """

    def __init__(self):

        self.providers = {
            "Gemini": GeminiService(),
            "Grok": GrokService(),
        }

    def ask(self, provider: str, message: str) -> str:
        """
        Send a message to the selected provider.

        Parameters
        ----------
        provider : str
            Name of the selected AI provider.

        message : str
            User's question.

        Returns
        -------
        str
            AI response.
        """

        service = self.providers.get(provider)

        if service is None:
            return "❌ Unknown AI provider."

        return service.generate_response(message)

    def available_providers(self):
        """
        Returns a list of available providers.
        """

        return list(self.providers.keys())