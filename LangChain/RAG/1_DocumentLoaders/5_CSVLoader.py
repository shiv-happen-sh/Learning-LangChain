from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path='Sample.csv')

docs = loader.load()

print(docs) #Creates a list of document objects. Each row turns into a document object
print(docs[0])#Represents the first row as a Document Object

#There are many more Document Loaders depending upon the usecase