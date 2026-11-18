#THE CODE HAS SOME ERRORS AND NEED TO BE DEBUGGED AS OF 17/11/2026 :)

from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS #Facebook AI Similarity Search
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

#Earlier there was no concept of langchain_community and the imports were totally different

loader = TextLoader("requirements.txt") #This loader object stores the configurations such as file path and other metadata about the file
documents = loader.load() #The actually loads the file content

print(documents)

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
docs = text_splitter.split_documents(documents)#This splits the text into smaller chunks

vectorstore = FAISS.from_documents(docs, GoogleGenerativeAIEmbeddings())#Converts the text into embeddings and stores into FAISS

retriever = vectorstore.as_retriever() #Creates a retriever to fetch relevant documents

query = "What are the key takeaways from the document?"
retrieved_docs = retriever._get_relevant_documents(query)#Manually retrieving relevant documents

retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])
#Combining retrieved text into a single prompt

llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

prompt = f"Based on the following text, answer the question: {query}\n\n{retrieved_text}"
answer = llm.invoke(prompt)

print(answer)

#Here as well we have to use different functions at each step which can be automated using a chain.