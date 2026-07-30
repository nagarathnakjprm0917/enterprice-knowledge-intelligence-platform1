from ekip.pipelines.rag_pipeline import RAGPipeline


def main():

    pipeline = RAGPipeline()

    history = []

    # Question 1

    question_1 = (
        "How many casual leaves do employees get?"
    )

    answer_1 = pipeline.run(
        question=question_1,
        history=history,
    )

    print()
    print("=" * 80)
    print("QUESTION 1")
    print("=" * 80)
    print(question_1)

    print()
    print("ANSWER 1")
    print("=" * 80)
    print(answer_1)

    # Add first conversation turn

    history.append(
        {
            "role": "user",
            "content": question_1,
        }
    )

    history.append(
        {
            "role": "assistant",
            "content": answer_1,
        }
    )

    # Question 2

    question_2 = (
        "What about approval?"
    )

    answer_2 = pipeline.run(
        question=question_2,
        history=history,
    )

    print()
    print("=" * 80)
    print("QUESTION 2")
    print("=" * 80)
    print(question_2)

    print()
    print("ANSWER 2")
    print("=" * 80)
    print(answer_2)


if __name__ == "__main__":

    main()