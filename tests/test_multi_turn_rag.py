from ekip.pipelines.rag_pipeline import RAGPipeline


def main():

    pipeline = RAGPipeline()

    history = []

    questions = [

        "How many casual leaves do employees get?",

        "What about approval?",

        "Who needs to approve it?",

        "Is manager approval mandatory?",
    ]

    for index, question in enumerate(
        questions,
        start=1,
    ):

        answer = pipeline.run(
            question=question,
            history=history,
        )

        print()
        print("=" * 80)

        print(
            f"QUESTION {index}"
        )

        print("=" * 80)

        print(question)

        print()
        print(
            f"ANSWER {index}"
        )

        print("=" * 80)

        print(answer)

        # Add conversation turn

        history.append(
            {
                "role": "user",
                "content": question,
            }
        )

        history.append(
            {
                "role": "assistant",
                "content": answer,
            }
        )


if __name__ == "__main__":

    main()