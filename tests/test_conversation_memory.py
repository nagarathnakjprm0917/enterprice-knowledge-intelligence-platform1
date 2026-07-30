from ekip.memory.conversation_memory import (
    ConversationMemory,
)


memory = ConversationMemory()


memory.add_user_message(
    "How many casual leaves do employees get?"
)


memory.add_assistant_message(
    "Employees get 12 casual leaves per year."
)


memory.add_user_message(
    "What about approval?"
)


messages = memory.get_messages()


for message in messages:

    print(
        f"{message['role']}: "
        f"{message['content']}"
    )