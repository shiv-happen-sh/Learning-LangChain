from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2', output_dimensionality=32)

documents = [
    "Delhi is the capital of India.",
    "Morocco is the capital of Russia.",
    "Paris is the capital of France."
]

result = embedding.embed_documents(documents)

print(result[0], '\n\n')
print(result[1], '\n\n')
print(result[2])