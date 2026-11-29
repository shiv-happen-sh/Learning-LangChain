from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

#STEP 1a : INDEXING (Document Ingestion)
video_id = "X0btK9X0Xnk" #Only the ID not the URL
try:
    #If language is not mentioned it gives the best transcripts among all the transcripts available

    #Initially we used the code below to get the transcript but the new method fetch is not a static class method and thus can be applied to instances of the class thus we have to first create an object of the class YoutubeTranscriptAPI, also it returns an object instead of the standard list thus we need to add the .to_raw_data() at the end to get the dictionary we needed with the timestamp, durationa and the content
    #transcript_list = YouTubeTranscriptApi.get_transcript(video_id=video_id, languages=["en", "hi"])
    transcript_list = YouTubeTranscriptApi().fetch(video_id=video_id, languages=["en", "hi"]).to_raw_data()

    print(transcript_list) #List of such objects: {'text': 'हाय गाइज़, माय नेम इज नितेश एंड यू आर', 'start': 0.0, 'duration': 4.24},

    #Flattening it to a plain list as the transcirpt list returns chunks with some content, ther duration for which they stayed on the screen and the timestamp when they came in the video
    transcript = " ".join(chunk["text"] for chunk in transcript_list)
    print(transcript)
except TranscriptsDisabled:
    print("No captions available for this video.")

#STEP 1b : Indexing (Text Splitting)
splitter = RecursiveCharacterTextSplitter(
    chunk_size = 3000,
    chunk_overlap = 600
)

chunks = splitter.create_documents([transcript]) #Using create_documents instead of split_documents because create_documents first makes the datatype into Document object and then splits it, and create_document method expects multiple texts thus we are passing a list instead of just the transcript
print(len(chunks))

#STEP 1c and 1d : Indexing (Embedding Generation and Storing in Vector Store)

embeddings = GoogleGenerativeAIEmbeddings(model='gemini-embedding-2')
vector_store = FAISS.from_documents(chunks, embeddings)

vector_store.index_to_docstore_id #Basically mapping the indexes to the Documents as FAISS just stores the indexes and embeddings, langchain just stores the Documents thus we use this method to map the two

#STEP 2 : Retrieval

retriever = vector_store.as_retriever(
    search_type = "similarity",
    search_kwargs={'k': 4}
)

#STEP 3 : Augmentation

llm = ChatGoogleGenerativeAI(model = 'gemini-3.5-flash-lite')

prompt = PromptTemplate(
    template="""
        You are a helpful AI assistant.
        Answer ONLY from the provided transcript context.
        If the context is insufficeint just answer 'I don't know.' 
        
        {context}
        Question: {question}
        """
)

question = "What is RAG? Answer in 5 lines"
retrieved_docs = retriever.invoke(question)

context_text = "\n\n".join(doc.page_content for doc in retrieved_docs) #removes the id and other metadatas from the extracted chunks and just keeps their content and truncates them.

final_prompt = prompt.invoke({'context':context_text, 'question':question})

#STEP 4 : Generation

answer = llm.invoke(final_prompt)
print(answer.content['text'])
