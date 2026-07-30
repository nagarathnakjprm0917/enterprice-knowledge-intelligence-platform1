from langchain_ollama import ChatOllama

from ekip.config.settings import settings
from ekip.logger.logging import logger


class LLMService:
    """
    Enterprise LLM Service.

    Responsible for loading the configured LLM.
    """

    def __init__(self):

        logger.info(
            f"Loading LLM: {settings.OLLAMA_MODEL}"
        )

        self.llm = ChatOllama(
            model=settings.OLLAMA_MODEL,
            base_url=settings.OLLAMA_BASE_URL,
            temperature=0,
        )

        logger.info("LLM initialized successfully.")

    def get_llm(self):
        return self.llm