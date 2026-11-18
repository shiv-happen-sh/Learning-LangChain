from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path=r'Sample_Books\.', #Mention the path
    glob='*.pdf', #Mention the type of files need to be loaded
    loader_cls=PyPDFLoader #Mentions the loader that we are going to use to load the files
)

docs = loader.load() #Use loader.lazy_load() if needed

print(len(docs)) #Should return the combined number of pages of both the PDFs (or Books in this case)
