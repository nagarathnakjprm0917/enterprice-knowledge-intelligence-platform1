from ekip.prompts.prompt_builder import PromptBuilder


builder = PromptBuilder()

prompt = builder.get_prompt()

messages = prompt.invoke(
    {
        "context": "Employees are entitled to 12 casual leaves per year.",
        "question": "How many casual leaves do employees get?"
    }
)

for message in messages.messages:

    print("=" * 70)

    print(message.content)