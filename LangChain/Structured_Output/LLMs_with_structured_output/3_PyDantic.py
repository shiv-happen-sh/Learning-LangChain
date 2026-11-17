#Unlike TypedDict, Pydantic actually checks the values given in the keys, whether they are in the defined DataType or not

from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):

    name: str
    age: Optional[int] = None #None has to be set in pydantic in case of no given value 
    email: Optional[EmailStr] = None #Email Str is also a data type provided by pydantic, it basically checks for an '@' symbol in the str, if not their it throws an error 
    cgpa: Optional[float] = Field(default=None, gt=10, lt=20, description='Decimal value representing the cgpa of the student')#Field helps provide a range to the attribute, the default value is set to None if the field is optional and the description works like Annotate in TypedDict

new_student = {'name': 'shivansh'}

student = Student(**new_student)
print(student)

#new_student = {'name': 32}

#student = Student(**new_student)
#print(student) 
#This will throw an error because name is supposed to be a string, and python can't convert int to string

print(student.name)

new_student = {'name': 'shivansh', 'age': '32', 'email': 'abc@gmail.com', 'cgpa': '15.35'}

student = Student(**new_student)
print(student)
#This will not throw an error inspite of having str in place of int because pydantic implicitly has the capability to convert it from str to int datatype

#To convert the student pydantic obj to a dict we can do the following:
student_dict = dict(student)
print(student_dict)

#To convert the student pydantic obj to json we can do the following:
student_json = student.model_dump_json()
print(student_json)