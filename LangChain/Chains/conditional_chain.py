from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda
#RunnableLambda converts or basically makes a lambda function act like a chain
from typing import Literal
from pydantic import BaseModel, Field
from dotenv import load_dotenv

#THE CODE NEEDS A BIT OF DEBUGGING AS OF 10/23/2026

load_dotenv()

class Feedback(BaseModel):
    sentiment: Literal['Positive', 'Negative'] = Field(description='Give the sentiment of the feedback')

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser_1 = StrOutputParser() 

parser_2 = PydanticOutputParser(pydantic_object=Feedback)

prompt_1 = PromptTemplate(
    template='Classify the sentiment of the following feedback text into positive or negative \n{feedback} \n{format}',
    partial_variables={'format_instruction': parser_2.get_format_instructions()}
) #We want the LLM to respond to this with the same sentiment everytime for the same feedback, i.e. either positive always or negative always given that the feedback i gave has not changed while invoking the chain

classifier_chain = prompt_1 | model | parser_2

prompt_2 = PromptTemplate(
    template='Write an appropriate response to this positive feedback \n{feedback}'
)

prompt_3 = PromptTemplate(
    template='Write an appropriate response to this negative feedback \n{feedback}'
)
branch_chain = RunnableBranch(
    (lambda x: x['sentiment'] == 'positive', prompt_2 | model | parser_1),
    (lambda x: x['sentiment'] == 'negative', prompt_3 | model | parser_1),
    RunnableLambda(lambda x: "Could not find sentiment") #Generally a chain is executed here(basically the default case in switch)
)

chain = classifier_chain | branch_chain

result = chain.invoke({'feedback': 'This is a terrible phone!'})

print(result)

chain.get_graph().print_ascii()