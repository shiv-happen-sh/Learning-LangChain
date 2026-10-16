#LLM is a general purpose language models, kinda old now and langchain is drifitng away from them

from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model='GPT-5.6 Sol', max_tokens=100)

result = llm.invoke("What is the capital of India?")
print(result)