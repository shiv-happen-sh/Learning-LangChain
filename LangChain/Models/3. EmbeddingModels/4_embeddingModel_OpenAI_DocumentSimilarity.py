from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=300)

documents = [
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God of Cricket', holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers."
]

query = 'Tell me about Virat Kohli'

doc_embeddings = embedding.embed_documents(documents)
query_embedding = embedding.embed_query(query)

scores = cosine_similarity([query_embedding], doc_embeddings)[0]#The result is a 2-D list, thus we extract the first 1-D list by using [0] at the end

index, score = sorted(list(enumerate(scores)),key=lambda x:x[1])[-1] #enumerate attacthes a number to each score value in the extracted 1-D list i.e. [(0, score1), (1, score2) and so on...]
#after inserting the numbers that tell map the actual doc line, i.e. The first line will get the index 0 in the list, the second line gets 1 and so on...
#this is done because if we sort the list without any changes then we would get a sorted list, but won't know after sorting that the score which came the highest i.e. the best match for the given query is represented by which doc line? is it 1, 2 or 3?
#using an index value and sorting based on the scores(x[1] means scores as x[0] is now an index value we gave using enumerate), we will sort the scores and still have access to which doc line the score belonged to

print(query)
print(documents[index])
print("similarity score is:", score)