#In this file i use str Output parser

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

template1 = PromptTemplate(
    template="Write a detailed report on {topic}"
)
template2 = PromptTemplate(
    template="Write a 5 line summary the following text. \n {text}"
)

# prompt1 = template1.invoke({'topic': 'blackhole'})
# result1 = model.invoke(prompt1)

# prompt2 = template2.invoke({'text': result1.content})
# result2 = model.invoke(prompt2)

# if isinstance(result2.content, list):
#     print(result2.content[0]['text'])
# else:
#     print(result2.content)

#Instead of all the above code i can simply write it like this!!

parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser
#Yes it's this easy!!!!!!!!!!!!!!!!!!!!!!!!

result = chain.invoke({'topic': 'blackhole'})

print(result)