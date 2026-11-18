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

#The prompt needs to be formatted using .format and then the model needs to be invoked, although this process is done in every langchain application there was no single automated function to do both of these things for us, that's where langchain developers though of introducing chains, where each chain serves a different purpose automating these tasks...
#Refer the file '\Chains.png' for some of the many chains developed by the langchain developers.


