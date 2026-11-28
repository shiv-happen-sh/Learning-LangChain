from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

embdding = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')

docs = [
    Document(page_content="LangChain makes it easy to work with LLMs."),
    Document(page_content="LangChain is used to build LLM based applications."),
    Document(page_content="Chroma is used to store and search document embeddings."),
    Document(page_content="Embeddings are vector representations of text."),
    Document(page_content="MMR helps you get diverse results when doing similarity search."),
    Document(page_content="LangChain supports Chroma, FAISS, Pinecone, and more."),
]

vector_store = FAISS.from_documents(
    documents = docs,
    embedding=embdding
)

retriever = vector_store.as_retriever(
    search_type = "mmr",
    search_kwargs = {"k": 3, "lambda_mult": 1} #lambda_mult represents relevance diversity balance, setting it to 1 means default i.e. it will work like a normal retriver, setting it to 0 means that it will give the most diverse results possible i.e. 0 relevance between the results given but all related to the query ofc 
)

query = "What is langchain?"

result = retriever.invoke(query)

for i, doc in enumerate(result):
    print(f"\n--- Result{i + 1} ---")
    print(doc.page_content)