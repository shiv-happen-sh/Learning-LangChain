#CODE MIGHT HAVE SOME BUGS!!!

#Split text based on their meaning (semantic)

from langchain_experimental.text_splitter import SemanticChunker 
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')

splitter = SemanticChunker(
    embedding,
    #Take SD of all the cosine similarities of the embeddings produced and separate a chunk whenever the embedding is 1 satndard deviation away from the similarity.
    breakpoint_threshold_type = 'standard_deviation', 
    breakpoint_threshold_amount= 1
)

text = '''
Farmers were working hard in the fields, preparing the soil and planting seeds for the next season. The sun was bright, and the air smelled of earth and fresh grass.
The Indian Premier League (IPL) is the biggest cricket league in the world. People all over the world watch the matches and cheer for their favourite teams.   Terrorism is a big danger to peace and safety. It causes harm to people and creates fear in cities and villages. When such attacks happen, they leave behind pain and sadness. To fight terrorism, we need strong laws, alert security forces, and support from people who care about peace and safety.
'''

#The text above is divided into sentences, then the sentences with a high similarity are merged into one chunk and rest are kept as is

chunks = splitter.split_text(text)
print(chunks[0], '\n', chunks[1])
