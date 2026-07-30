from langchain_core.prompts import ChatPromptTemplate

from ekip.logger.logging import logger

class PromptBuilder:

        """ Responsible for creating prompts
        used by the RAG pipeline. """

        def __init__(self):

            self.prompt = ChatPromptTemplate.from_template(
                """

        You are an enterprise knowledge assistant.

        Your task is to answer the user's question using ONLY
        the information provided in the context.

        Follow these rules strictly:

        1. Use only the provided context to answer the question.

        2. Do not use your own knowledge, assumptions, or external information.

        3. Do not invent, guess, or hallucinate any facts.

        4. If the context does not contain enough information
        to answer the question, respond exactly with:

        "I could not find the answer in the provided documents."

        5. If the context contains irrelevant information,
        ignore it and use only the information relevant
        to the user's question.

        6. Keep the answer concise, clear, and directly focused
        on the user's question.

        7. If the answer contains a number, date, policy rule,
        or other factual information, ensure it is supported
        by the provided context.

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
        )

    
            logger.info(
                "RAG prompt template initialized."
            )

        def get_prompt(self):

            return self.prompt
