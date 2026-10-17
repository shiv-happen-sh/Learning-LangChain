#Multi Turn Conversation - Static Message
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

chat_history = []

while(True):
    user_input = input('You: ')
    if user_input == 'Exit':
        break
    chat_history.append(user_input)
    result = model.invoke(chat_history)
    if isinstance(result.content, list):
        chat_history.append(result.content[0]['text'])
        print("AI: ", result.content[0]['text'])
    else:
        chat_history.append(result.content)
        print("AI: ", result.content)
#It doesn't have context yet, i.e. if no chat history used:
# You: Which is bigger? 0 or 2 
# AI:  **2** is bigger than 0.
# You: Multiply the bigger number by 10
# AI:  It looks like you forgot to provide the numbers! Please give me two (or more) numbers, and I will multiply the bigger one by 10 for you.

#After using chat history we get:
# You: Which one's bigger 0 or 2?
# AI:  **2** is bigger than 0.
# You: Multiply the bigger number by 10
# AI:  The bigger number is **2**. 

# Multiplying 2 by 10 gives **20**.

print(chat_history)

#LIMITATION: The chat_history contains all the text exchnaged in the conversation but doesn't tell which text was provided by whom? i.e.
#['Hello!', 'Hello! How can I help you today?', 'Which is bigger 0 or 2?', 'Hello! \n\n**2** is bigger than 0.', 'Multiply the bigger by 10', '**20** (since 2 × 10 = 20)']
#The above chat_history doesn't tell who said 'Hello', whether it was the user or the AI