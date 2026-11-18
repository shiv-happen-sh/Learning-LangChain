#RunnableSequence is used to connect two runnables sequentially (The Runnable Connector we built in the fake implementation of runnables is an example of RunnableSequence)

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence

load_dotenv()

prompt1 = PromptTemplate(
    template='Write a joke about {topic}'
)

prompt2 = PromptTemplate(
    template='Explain the joke {joke}'
)

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser = StrOutputParser()

chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

result = chain.invoke({'topic':'AI'})

print(result)

#Going forward RunnableSequence will be used in every other RunnablePrimitives as well, like it's the most basic primitive that is used everywhere.
#This gave birth to LCEL (LangChain Expression Language) which helps define RunnableSequence using Pipe Operators '|'.
#Eg. chain1 | chain2 | chain3... and so on instead of RunnableSequence(chain1, chain2, chain3...)