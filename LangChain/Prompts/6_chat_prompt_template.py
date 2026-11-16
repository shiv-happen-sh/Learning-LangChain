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

#We are using ChatPromptTemplate instead of just PromptTemplate, because with ChatPromptTemplate we can define roles like human, system, ai, assistant or user (These are the only roles that can be used).
#With PromptTemplate it will just be a normal template with a prompt without any distinction of user message or ai message or assistant message or whatever.

prompt = chat_template.invoke({'domain': 'cricket', 'topic': 'fine leg'})

print(prompt)