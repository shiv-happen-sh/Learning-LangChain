#Give the retriever a query, it hits the Wiki API and retrieves the most relevant content and returns Document objects.
from langchain_community.retrievers import WikipediaRetriever

retriever = WikipediaRetriever(top_k_results=2, lang="en")#Top 2 results in english language

query = "The geopolitical history of India and Pakistan from the perspective of a Chinese."

docs = retriever.invoke(query) #Retriever is a runnable!!!

for i, doc in enumerate(docs):
    print(f"\n--- Result {i + 1} ---")
    print(f"Content:\n{doc.page_content}...")