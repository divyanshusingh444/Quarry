from langchain_core.messages import SystemMessage, HumanMessage
from src.llms.openai import llm

reply = llm.invoke([
    SystemMessage(content="You are a concise assistant."),
    HumanMessage(content="Explain retrieval augmented generation. langchain and langgraph. Use python if necessary.")
])

print(reply.content)
print(reply.response_metadata.get("token_usage"))