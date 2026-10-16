from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash', temperature=0)

result = model.invoke("Write a poem in 10 lines about college")

if isinstance(result.content, list):
    print(result.content[0]['text'])
else:
    print(result.content)
