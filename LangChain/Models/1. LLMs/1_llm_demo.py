from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model='GPT-5.6 Sol')

result = llm.invoke("What is the capital of India?")
print(result)