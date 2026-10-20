from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

prompt_1 = PromptTemplate(
    template="Generate a detailed report on {topic}"
)

prompt_2 = PromptTemplate(
    template="Generate a 5 pointer summary from the following \n{text}"
)

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser = StrOutputParser()

chain = prompt_1 | model | parser | prompt_2 | model | parser

result = chain.invoke({'topic': 'unemployment in India'})

print(result)

chain.get_graph().print_ascii()