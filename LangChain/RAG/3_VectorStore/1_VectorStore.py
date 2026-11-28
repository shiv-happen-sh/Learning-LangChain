from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

doc1 = Document(
    page_content='Virat Kohli is one of the most successful and consistent batsmen in IPL history. Known for his aggressive batting style and fitness, he has led the Royal Challengers Bangalore in multiple seasons.',
    metadata={'team':'Royal Challengers Bangalore'}
)

doc2 = Document(
    page_content="Rohit Sharma is the most successful captain in IPL history, leading Mumbai Indians to five titles. He's known for his calm demeanor and ability to play big innings under pressure.",
    metadata={'team':'Mumbai Indians'}
)

doc3 = Document(
    page_content='MS Dhoni, famously known as Captain Cool, has led Chennai Super Kings to multiple IPL titles. His finishing skills, wicketkeeping, and leadership are legendary.',
    metadata={'team':'Chennai Super Kings'}
)

doc4 = Document(
    page_content='Jasprit Bumrah is considered one of the best fast bowlers in T20 cricket. Playing for Mumbai Indians, he is known for his yorkers and death-over expertise.',
    metadata={'team':'Mumbai Indians'}
)
doc5 = Document(
    page_content='Ravindra Jadeja is a dynamic all-rounder who contributes with both bat and ball. Representing Chennai Super Kings, his quick fielding and match-winning performances make him a key player.',
    metadata={'team':'Chennai Super Kings'}
)

embedding = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')

vector_store = Chroma(
    embedding_function=embedding,
    persist_directory='Chroma_DB_For_Vector_Store', #Directory to store the embeddings into
    collection_name='sample_1'
)

docs = [doc1, doc2, doc3, doc4, doc5]

#Defining custom IDs 
doc_ids = ["Kohli_1", "Rohit_2", "Dhoni_3", "Bumrah_4", "Jadeja_5"]

# Adding docs with IDs
vector_store.add_documents(docs, ids=doc_ids)

#view documents
vector_result = vector_store.get(include=['embeddings', 'documents', 'metadatas'])

print(vector_result)

bowlers = vector_store.similarity_search( #use similarity_search_with_score to get the score along the output, the less the score the better it is as score represents the distance between the two vectors
    query='Who among these are bowlers?',
    k=2 #Allows to output two top responses
    #use filter={'team':'Chennai Super Kings'} to search only within the docs having team as CSK
)

print(bowlers)

#updating documents
updated_doc1 = Document(
    page_content="Virat Kohli, the former captain of Royal Challengers Bangalore (RCB), is renowned for his aggressive leadership and consistent batting performances. He holds the record for the most runs in IPL history, including multiple centuries in a single season. Despite RCB not winning an IPL title under his captaincy, Kohli's passion and fitness set a benchmark for the league. His ability to chase targets and anchor innings has made him one of the most dependable players in T20 cricket.",
    metadata={"team": "Royal Challengers Bangalore"}
)

vector_store.update_document(document_id = 'Kohli_1', document = updated_doc1)

vector_result = vector_store.get(include=['embeddings', 'documents', 'metadatas'])
print(vector_result)

#delete documents
vector_store.delete(ids=['Kohli_1'])

vector_result = vector_store.get(include=['embeddings', 'documents', 'metadatas'])
print(vector_result)