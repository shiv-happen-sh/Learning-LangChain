from langchain_community.document_loaders import WebBaseLoader
from bs4 import BeautifulSoup #WebBaseLoader uses BeautifulSoup for the work it does

url = 'https://docs.langchain.com/'
loader = WebBaseLoader(url)

docs = loader.load()

print(len(docs))
print(docs)
