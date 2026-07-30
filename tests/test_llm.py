from ekip.llm.llm_service import LLMService

service = LLMService()

llm = service.get_llm()

response = llm.invoke("Say hello in one sentence.")

print(response.content)