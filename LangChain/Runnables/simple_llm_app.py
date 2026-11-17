from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt = PromptTemplate(
    template="Suggest a catchy blog title about the topic: {topic}"
)

topic = input("Enter the topic: ")

formatted_prompt = prompt.format(topic = topic)

blog_title = model.invoke(formatted_prompt)

print("Generated Blog Title: ", blog_title)
