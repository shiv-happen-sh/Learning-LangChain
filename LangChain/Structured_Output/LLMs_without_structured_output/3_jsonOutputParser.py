from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

parser = JsonOutputParser()

template = PromptTemplate(
    template="Give me the name, age and city of a fictional person \n{format_instruction}",
    input_variables=[], #This list contains all the placeholders in the template, i don't use it because in the updated versions of langchain, it automatically fills in the placeholders without the need for the input_variables list
    partial_variables={'format_instruction': parser.get_format_instructions()} #It's called a partial variable because it's not called at runtime, if it was then it would have been called input_variable only
)

prompt = template.format() #fills the placeholder format_instruction, this can be omitted while using a chain
#No args in format because i already gave it in partial_variables field inside the promptTemplate
#could also have removed partial_variables and instead done prompt = template.format(format_instructions=parser.get_fromat_instructions())

print(prompt)
#The output comes out like this:
# Give me the name, age and city of a fictional person 
# Return a JSON object. 
#This 'Return a JSON object is inserted in the prompt by the 

result = model.invoke(prompt)
print(result)
if isinstance(result.content, list):
    final_result = parser.parse(result.content[0]['text'])
else:
    final_result = parser.parse(result.content)

print(final_result)
print(type(final_result))