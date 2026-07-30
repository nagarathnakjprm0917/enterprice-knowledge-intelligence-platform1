from ekip.pipelines.llm_pipeline import LLMPipeline


pipeline = LLMPipeline()


context = """
Employees are entitled to 12 casual leaves per year.

Employees must obtain approval from their reporting manager
before taking leave.
"""


question = "with whom employees get approval for taking leave?"


answer = pipeline.run(
    question=question,
    context=context
)


print()
print("=" * 80)
print("QUESTION")
print("=" * 80)

print(question)


print()
print("=" * 80)
print("ANSWER")
print("=" * 80)

print(answer)