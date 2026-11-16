from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

#Earlier there was no concept of langchain_community and the imports were totally different

loader = TextLoader("docs.txt") #This loader object stores the configurations such as file path and other metadata about the file
documents = loader.load() #The actually loads the file content

print(documents)

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
docs = text_splitter.split_documents(documents)