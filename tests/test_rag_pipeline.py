from ekip.pipelines.rag_pipeline import RAGPipeline


pipeline = RAGPipeline()


question = (
    "What is the company's policy on international "
    "relocation?"
)


answer = pipeline.run(
    question
)


print()
print("=" * 80)

print("USER QUESTION")

print("=" * 80)

print(question)


print()
print("=" * 80)

print("AI ANSWER")

print("=" * 80)

print(answer)