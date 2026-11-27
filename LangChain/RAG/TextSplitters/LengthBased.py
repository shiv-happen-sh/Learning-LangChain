#Splitting Based on size of chunks, such as fixing number of characters or tokens per chunk
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

text = '''
Space exploration has led to incredible scientific discoveries. From landing on the Moon to exploring Mars, humanity continues to push the boundaries of what's possible beyond our planet.
These missions have not only expanded our knowledge of the universe but have also contributed to advancements in technology here on Earth. Satellite communications, GPS, and even certain medical imaging techniques trace their roots back to innovations driven by space programs.'''

splitter = CharacterTextSplitter(
    chunk_size = 200,
    chunk_overlap = 0, #Last five characters of the first chunk will be the first 5 characters for the next chunk. It helps retains context within two consecutive chunks. 10-20% recommended for RAG Applications.
    separator = ''
)

splitted_text = splitter.split_text(text)

print(splitted_text)

#Splitting a whole document
loader = PyPDFLoader('RAG\DocumentLoaders\sample.pdf')

docs = loader.load()

splitted_docs = splitter.split_documents(docs)

print(splitted_docs[0].page_content) #A list of Document Objects