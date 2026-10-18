from typing import TypedDict

class Person(TypedDict):

    name: str
    age: int

new_person: Person = {'name': 'shivansh', 'age': 18}
print(new_person)
#Note: Though i specified age as an integer, TypeDict class allows string values to be stored i.e.
new_person: Person = {'name': 'shivansh', 'age': '18'}
#In the above eg, age is a string and TypeDict doesn't throw an error for that
#Thus it's concluded that TypeDict doesn't throw error for changed formats
#TypeDict just specifies what datatype the key should be but doesn't prevent from changing it at runtime
print(new_person)
