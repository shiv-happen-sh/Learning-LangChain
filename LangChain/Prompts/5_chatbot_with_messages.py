#Multi Turn Conversation - Static Message
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

chat_history = [
    SystemMessage("You are a helpful AI Assisstant")
]

while(True):
    user_input = input("You: ")
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'Exit':
        break
    result = model.invoke(chat_history)
    if isinstance(result.content, list):
        chat_history.append(AIMessage(content=result.content[0]['text']))
        print("AI: ", result.content[0]['text'])
    else:
        chat_history.append(AIMessage(content=result.content))
        print("AI: ", result.content)

print(chat_history)
#Every message is now labeled as SystemMessage, AIMessage or HumanMessage

