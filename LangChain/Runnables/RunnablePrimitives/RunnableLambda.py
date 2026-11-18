#RunnableLambda allows us to apply custom Python Functions within an AI Pipeline, basically making a python function act as a runnable

#For eg. preprocessing data before sedning to AI, printing the total number of words in the joke as well after the jokes has been written

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableLambda, RunnablePassthrough, RunnableParallel, RunnableSequence

def word_counter(text): #Counts number of words in a given text
    return len(text.split())

load_dotenv()

prompt = PromptTemplate(
    template='Write a joke about {topic}'
)

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(word_counter)
})

chain = RunnableSequence(joke_gen_chain, parallel_chain)

result = chain.invoke({'topic':'AI'})

print(result)