from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

class Person(BaseModel):
    name: str = Field(description='Name of the person')
    age: int = Field(description='Age of the person')
    city: str = Field(description='Name of the city the person belongs to')

parser = PydanticOutputParser(pydantic_object=Person)

format_instructions = parser.get_format_instructions()

template = PromptTemplate(
    template=(
        "Generate the name, age, and city of a fictional {place} person.\n"
        "{format_instructions}"
    )
)

prompt = template.invoke({
    "place": "Indian",
    "format_instructions": format_instructions,
})

result = model.invoke(prompt)
print(result)

if isinstance(result.content, list):
    person = parser.parse(result.content[0]['text'])
else:
    person = parser.parse(result.content[0]['text'])  

print(person)