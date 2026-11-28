from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embdding = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')

vectorstore = FAISS.from_documents(
    documents = docs
)