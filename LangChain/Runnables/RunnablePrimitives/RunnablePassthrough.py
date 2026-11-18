#RunnablePassthrough is used to return the input as output without modifying it

#For eg, it's used when while running the Runnable Sequence if I need both the joke and the explanation from the AI"s response instead of just the joke's explanation
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnablePassthrough, RunnableParallel, RunnableSequence

load_dotenv()

prompt1 = PromptTemplate(
    template='Write a joke about {topic}'
)

prompt2 = PromptTemplate(
    template='Explain the joke {joke}'
)

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(prompt2, model, parser)
})

chain = RunnableSequence(joke_gen_chain, parallel_chain)

result = chain.invoke({'topic':'AI'})

print(result)
