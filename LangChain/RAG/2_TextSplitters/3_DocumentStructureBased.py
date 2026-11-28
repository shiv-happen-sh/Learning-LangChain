#Document Structure Based Text Splitting works on top of Recursive Text Splitting. It's basically Recursive Character Text Splitting but for Text of a particular format such as a markdown file, or a python code or any other language.
from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

markdown_text = '''
# 📘 Project Name: Smart Student Tracker

A simple Python-based project to manage and track student data,

---

## 🔍 Features

- Add new students with relevant info
- View student details
- Check if a student is passing
- Easily extendable class-based design

---

## 🛠️ Tech Stack

- Python 3.10+
- No external dependencies
'''

python_code = '''
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade  # Grade is a float (like 8.5 or 9.2)

    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}"

    def is_passing(self):
        return self.grade >= 6.0

# Example usage
student1 = Student("Aarav", 20, 8.2)
print(student1.get_details())

if student1.is_passing():
    print("The student is passing.")
else:
    print("The student is not passing.")
```[cite: 2]
'''

markdown_splitter = RecursiveCharacterTextSplitter.from_language(
    language = Language.MARKDOWN,
    chunk_size = 200,
    chunk_overlap = 0
)

markdown_chunks = markdown_splitter.split_text(markdown_text)
print(markdown_chunks)

python_splitter = RecursiveCharacterTextSplitter.from_language(
    language = Language.PYTHON,
    chunk_size = 400,
    chunk_overlap = 0
)

python_chunks = python_splitter.split_text(python_code)
print(python_chunks)