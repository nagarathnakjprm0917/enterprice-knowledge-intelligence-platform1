from typing import List, Dict


class ConversationMemory:
    """
    Manages conversation history for a user session.
    """

    def __init__(self):

        self.messages: List[Dict[str, str]] = []

    def add_user_message(
        self,
        message: str,
    ):

        self.messages.append(
            {
                "role": "user",
                "content": message,
            }
        )

    def add_assistant_message(
        self,
        message: str,
    ):

        self.messages.append(
            {
                "role": "assistant",
                "content": message,
            }
        )

    def get_messages(
        self,
    ) -> List[Dict[str, str]]:

        return self.messages

    def clear(self):

        self.messages = []