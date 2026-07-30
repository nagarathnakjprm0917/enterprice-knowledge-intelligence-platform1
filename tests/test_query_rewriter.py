from ekip.rag.query_rewriter import (
    QueryRewriter,
)


rewriter = QueryRewriter()


history = [

    {
        "role": "user",
        "content": (
            "How many casual leaves "
            "do employees get?"
        ),
    },

    {
        "role": "assistant",
        "content": (
            "Employees get 12 casual "
            "leaves per year."
        ),
    },
]


question = "What about approval?"


rewritten_question = rewriter.rewrite(
    question=question,
    history=history,
)


print()
print("=" * 80)

print("ORIGINAL QUESTION")

print("=" * 80)

print(question)


print()
print("=" * 80)

print("REWRITTEN QUESTION")

print("=" * 80)

print(rewritten_question)