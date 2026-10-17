#Multi Turn Conversation - Static Message
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

messages=[
    SystemMessage("You are a helpful assisstant"),
    HumanMessage("Tell me about langchain in a single line")
]

result = model.invoke(messages)

if isinstance(result.content, list):
    messages.append(AIMessage(result.content[0]['text']))
else:
    messages.append(AIMessage(result.content))

print(messages)