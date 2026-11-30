from langchain_core.tools import tool

#Method 1 : Using @tool (tool decorator)

#Step 1 : Creating a Function

def multiply(a, b):
    """Multiply two numbers"""  #It's not compulsory to add the doc string but is highly recommended as it tells the LLM what it is doing.
    return a * b

#Step 2 : Add type hints, This step is also not compulsory but again is highly recommended for the LLM
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

#Step 3 : Add tool decorator

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

result = multiply.invoke({'a': 3, 'b': 5})

print(result)

print(multiply.name) #Prints: multiply
print(multiply.description) #Prints: Multiply two numbers
print(multiply.args) #Prints: {'a': {'title': 'A', 'type': 'integer'}, 'b': {'title': 'B', 'type': 'integer'}}

#NOTE: Not all steps are to be done, only step 3 is enough

#Method 2 : Using Structured tool
from langchain_community.tools import StructuredTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a: int = Field(required=True, description="The first number to multiply")
    b: int = Field(required=True, description="The second number to multiply")

def multiply_func(a: int, b:int) -> int: #Type hints may not be given here as we already gave it in the class
    return a * b

multiply_tool = StructuredTool.from_function(
    func=multiply_func,
    name="multiply",
    description="Multiply two numbers",
    args_schema=MultiplyInput #Giving the argument schema
)

result = multiply_tool.invoke({'a': 3, 'b': 5})

print(result)

#Method 3 : Using BaseTool Class
from langchain.tools import BaseTool
from typing import Type

class MultiplyInput(BaseModel):
    a: int = Field(required=True, description="The first number to multiply")
    b: int = Field(required=True, description="The second number to multiply")

class MultiplyTool(BaseTool):
    name: str = "Multiply"
    description: str = "Multiply two numbers"

    args_schema: Type[BaseModel] = MultiplyInput

    def _run(self, a: int, b: int) -> int: #_run should be the exact name of the function
        return a * b

multiply_tool = MultiplyTool()

result = multiply_tool.invoke({'a': 3, 'b': 5})

print(result)