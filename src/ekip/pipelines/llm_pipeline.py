from ekip.llm.llm_service import LLMService
from ekip.prompts.prompt_builder import PromptBuilder
from ekip.logger.logging import logger


class LLMPipeline:
    """
    Enterprise LLM Pipeline.

    Responsible for:
    - Preparing the prompt
    - Calling the LLM
    - Returning the generated answer
    """

    def __init__(self):

        self.llm_service = LLMService()

        self.llm = self.llm_service.get_llm()

        self.prompt_builder = PromptBuilder()

        self.prompt = self.prompt_builder.get_prompt()

        logger.info(
            "LLM Pipeline initialized successfully."
        )

    def run(
        self,
        question: str,
        context: str
    ) -> str:
        """
        Generate an answer using the LLM.
        """

        logger.info(
            f"Generating answer for question: {question}"
        )

        messages = self.prompt.invoke(
            {
                "context": context,
                "question": question,
            }
        )

        response = self.llm.invoke(messages)

        answer = response.content

        logger.info(
            "LLM response generated successfully."
        )

        return answer