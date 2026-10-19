#Converts the LLMs response to a string, thats it

#Though gemini can give structured outputs, for now i will still be using gemini only but without with_structured_output function.
#This will make the gemini model behave like any other model which doesn't support structured output

#In this file i don't use the str Output Parser to get why do we need it
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

template1 = PromptTemplate(
    template="Write a detailed report on {topic}"
)
template2 = PromptTemplate(
    template="Write a 5 line summary the following text. \n {text}"
)

prompt1 = template1.invoke({'topic': 'blackhole'})
result1 = model.invoke(prompt1)

prompt2 = template2.invoke({'text': result1.content})
result2 = model.invoke(prompt2)

if isinstance(result2.content, list):
    print(result2.content[0]['text'])
else:
    print(result2.content)