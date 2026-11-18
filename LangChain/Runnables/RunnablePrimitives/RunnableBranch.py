#RunnableBranch allows us to conditionally route the input data to different chains or runnables based on custom logic

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda, RunnablePassthrough, RunnableParallel, RunnableSequence
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser = StrOutputParser()

prompt1 = PromptTemplate(
    template='Write a detailed report on {topic}'
)

prompt2 = PromptTemplate(
    template='Summarize the following text \n {text}'
)

report_gen_chain = RunnableSequence(prompt1, model, parser)

branch_chain = RunnableBranch(
    (lambda x: len(x.split()) > 500, RunnableSequence(prompt2, model, parser)),
    RunnablePassthrough
)

chain = RunnableSequence(report_gen_chain, branch_chain)

result = chain.invoke({'topic':'Russia vs Ukraine'})

print(result)