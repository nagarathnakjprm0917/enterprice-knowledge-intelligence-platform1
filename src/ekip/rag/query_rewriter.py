from typing import List, Dict

from langchain_core.prompts import ChatPromptTemplate

from ekip.llm.llm_service import LLMService
from ekip.logger.logging import logger


class QueryRewriter:
    """
    Converts conversational questions into
    standalone questions for retrieval.
    """

    def __init__(self):

        self.llm_service = LLMService()

        self.llm = self.llm_service.get_llm()

        self.prompt = ChatPromptTemplate.from_template(
            """
            You are a query rewriting assistant for an enterprise knowledge base.

            Your task is to rewrite ONLY the user's latest question into
            a standalone question that can be understood without the conversation history.

            IMPORTANT RULES:

            1. Preserve the exact topic mentioned in the latest user question.
            2. Do NOT replace a specific topic with a broader topic.
            3. If the latest question mentions "annual leave", the rewritten question
            MUST remain about annual leave.
            4. If the latest question mentions "sick leave", the rewritten question
            MUST remain about sick leave.
            5. If the latest question mentions "maternity leave", the rewritten question
            MUST remain about maternity leave.
            6. If the latest question mentions "paternity leave", the rewritten question
            MUST remain about paternity leave.
            7. Use conversation history ONLY to resolve ambiguous references such as:
            - it
            - this
            - that
            - they
            - them
            - what about it
            8. Do NOT answer the question.
            9. Do NOT add information that is not present in the latest question
            or necessary conversation context.
            10. Return ONLY the rewritten standalone question.

            Examples:

            Conversation:
            user: How many casual leaves do employees get?
            assistant: Employees receive 6 Casual Leave days annually.

            Latest Question:
            What about annual leave?

            Correct rewritten question:
            How many annual leave days do employees get?

            ---

            Conversation:
            user: How many casual leaves do employees get?
            assistant: Employees receive 6 Casual Leave days annually.

            Latest Question:
            What about sick leave?

            Correct rewritten question:
            How many sick leave days do employees get?

            ---

            Conversation:
            user: What are the rules for travel?
            assistant: Employees should follow the travel policy.

            Latest Question:
            What about domestic flights?

            Correct rewritten question:
            What is the policy for domestic flights?

            ---

            Conversation:
            user: How many annual leave days do employees get?
            assistant: Employees receive 18 Annual Leave days per year.

            Latest Question:
            What about sick leave?

            Correct rewritten question:
            How many sick leave days do employees get?

            Conversation History:
            {history}

            Latest User Question:
            {question}

            Standalone Question:
            """
        )
        

        logger.info(
            "Query Rewriter initialized successfully."
        )

    def rewrite(
        self,
        question: str,
        history: List[Dict[str, str]],
    ) -> str:
        """
        Rewrite a conversational question
        into a standalone question.
        """

        if not history:

            return question

        history_text = "\n".join(
            [
                f"{message['role']}: "
                f"{message['content']}"
                for message in history
            ]
        )

        messages = self.prompt.invoke(
            {
                "history": history_text,
                "question": question,
            }
        )

        response = self.llm.invoke(
            messages
        )

        rewritten_question = (
            response.content.strip()
        )

        logger.info(
            f"Original question: {question}"
        )

        logger.info(
            f"Rewritten question: "
            f"{rewritten_question}"
        )

        return rewritten_question