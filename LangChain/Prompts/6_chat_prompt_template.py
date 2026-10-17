#Multi Turn Conversations - Dynamic Prompt
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

#Using the below code is wrong, because it prints the placeholders as literal text

# chat_template = ChatPromptTemplate([
#     SystemMessage("Your are a helpful {domain} expert"),
#     HumanMessage("Explain in simple terms, what is {topic}")
# ])

#Thus langchain provided a tuple format for this:

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert'),
    ('human', 'Explain in simple terms, what is {topic}')
])

prompt = chat_template.invoke({'domain': 'cricket', 'topic': 'fine leg'})

print(prompt)