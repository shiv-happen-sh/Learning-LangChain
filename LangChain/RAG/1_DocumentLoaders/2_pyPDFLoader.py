from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('sample.pdf')

docs = loader.load()

print(docs) #Returns a list of Document Objects. Each page contributes to a single Document Object
print(type(docs[0]), len(docs))