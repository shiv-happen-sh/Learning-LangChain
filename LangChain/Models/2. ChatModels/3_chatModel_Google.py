from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash', temperature=1.7, max_output_tokens=1000)

result = model.invoke("Capital of India is in one word?")

print(result)
if isinstance(result.content, list):
    print(result.content[0]['text'])
else:
    print(result.content)
