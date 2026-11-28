from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

prompt = PromptTemplate(
    template = 'Write a summary of the following text \n {text}' 
)

parser = StrOutputParser()

loader = TextLoader('Sample.txt', encoding='utf-8')

docs = loader.load() #docs is a python list whereas docs[0] is a Document Object which contains metadata and page content

chain = prompt | model | parser

result = chain.invoke({'text': docs[0].page_content})

print(result)


