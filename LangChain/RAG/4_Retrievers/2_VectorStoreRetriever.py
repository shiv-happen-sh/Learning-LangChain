#store docs in a db like chromadb or faiss etc
#each document is converted into a dense vector (or just vector) using an embedding model
#when user enters the query, it's also turned into a vector, retriver compares the docs with the query and returns the k most similar document

from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

documents = [
    Document(page_content="LangChain helps developers build LLM applications easily."),
    Document(page_content="Chroma is a vector database optimized for LLM-based search."),
    Document(page_content="Embeddings convert text into high-dimensional vectors."),
    Document(page_content="OpenAI provides powerful embedding models."),
]

embedding = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')

vector_store = Chroma.from_documents(
    embedding_function=embedding,
    documents=documents,
    collection_name='sample_2'
)

retriever = vector_store.as_retriever(search_kwargs={'k':2})

query = 'What is Chroma used for?'

results = retriever.invoke(query)


