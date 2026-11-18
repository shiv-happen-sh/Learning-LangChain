#RunnableParallel is used to connect two runnables parallely

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableParallel, RunnableSequence

load_dotenv()

prompt1 = PromptTemplate(
    template='Write a 3-4 line tweet about {topic}'
)

prompt2 = PromptTemplate(
    template='Write a 3-4 line review about {topic}'
)

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser = StrOutputParser()

chain = RunnableParallel({
    'tweet': RunnableSequence(prompt1, model, parser),
    'review': RunnableSequence(prompt2, model, parser)
})

result = chain.invoke({'topic':'AI'})

print(result)
print(result['tweet'])
print(result['review'])