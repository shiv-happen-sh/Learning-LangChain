from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

messages = [
    SystemMessage(content='You are a helpful assistant'),
    HumanMessage(content='Tell me about LangChain'),
]

result = model.invoke(messages)

if isinstance(result.content, list):
    messages.append(AIMessage(content=result.content[0]['text']))
else:
    messages.append(AIMessage(content=result.content))

for msg in messages:
    if isinstance(msg, SystemMessage):
        print(f"SYSTEM: {msg.content}\n")
    elif isinstance(msg, HumanMessage):
        print(f"YOU: {msg.content}\n")
    elif isinstance(msg, AIMessage):
        print(f"AI: {msg.content}\n")