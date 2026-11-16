from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model='claude-3-5-sonnet-20241022')

result = model.invoke("What is the capital of India")

if(isinstance(result.content, list)):
    print(result.content[0]['text'])
else:
    print(result.content)