from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
#earlier the RunnableParallel method was used which was present in langchain.schema.runnable but now its been deprecated and we use langchain-core package instead
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv

load_dotenv()

prompt_1 = PromptTemplate(
    template='Generate short and simple notes on the following text \n{text}'
)

prompt_2 = PromptTemplate(
    template='Generate 5 short questions and answers from the following text \n{text}'
)

prompt_3 = PromptTemplate(
    template='Merger the provided notes and quiz into a single document \nnotes -> {notes} and quiz -> {quiz}'
)

model_1 = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

model_2 = ChatGroq(model='openai/gpt-oss-120b')

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'notes': prompt_1 | model_1 | parser,
    'quiz': prompt_2 | model_2 | parser
})

merge_chain = prompt_3 | model_1 | parser 

chain = parallel_chain | merge_chain

text = "Linear regression is a statistical method for describing the relationship between a numerical outcome and one or more input variables. It fits a line—or, with several inputs, a plane or higher-dimensional surface—to observed data. The simplest model is written as y = β₀ + β₁x + ε, where y is the outcome, x is the predictor, β₀ is the intercept, β₁ is the slope, and ε represents unexplained variation. The slope estimates how much the predicted outcome changes when the predictor increases by one unit. For example, a model might estimate how house size relates to sale price. With multiple linear regression, several predictors—such as size, location, and age—can be included. Each coefficient describes the predictor’s association with the outcome while holding the other included variables constant. Linear regression is valued for its simplicity and interpretable results. However, its predictions depend on data quality and whether the model suits the problem. A relationship found in data does not by itself prove causation, and performance on new data should be tested separately.' A common fitting method, ordinary least squares, selects coefficients that minimize the sum of squared differences between observed values and model predictions. Analysts assess performance using measures such as mean absolute error, root mean squared error, and R², alongside checks of residuals and model assumptions."

result = chain.invoke({'text': text})

print(result)

chain.get_graph().print_ascii()
