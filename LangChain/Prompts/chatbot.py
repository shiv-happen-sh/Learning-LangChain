# Static Prompt Conversation

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

chat_history = [SystemMessage(content='You are a helpful AI assistant')]

while True:
    user_input = input("You: ", )
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit' or user_input ==  'EXIT' or user_input == 'Exit':
        break
    result = model.invoke(chat_history)

    if isinstance(result.content, list):
        print("AI: ", result.content[0]['text'])
        chat_history.append(result.content[0]['text'])
    else:
        print("AI: ", result.content)
        chat_history.append(AIMessage(content=result.content))

print(chat_history)