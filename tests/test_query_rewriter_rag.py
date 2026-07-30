from ekip.rag.query_rewriter import QueryRewriter


def main():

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

    rewritten = rewriter.rewrite(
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

    print(rewritten)


if __name__ == "__main__":

    main()