from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from pydantic import BaseModel, Field, EmailStr
from typing import Literal

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

#schema for the data format

#Annotated? -> sometimes just giving the key might not give the LLM a clear idea of what i want,for that i can use Annotated keyword along with the key datatype.

#Optional? -> sometimes the key has to be made optional i.e. the LLM hs the choice to give its value depending on the text given
class Review(BaseModel):
    key_themes: list[str] = Field(description="Write down all the key themes discussed in a list")
    summary: str = Field(description="Summarise in around one third of the given words")
    sentiment: Literal["pos", "neg"] = Field(description='Return sentiment of the review, either negative, positive or neutral')
    pros: list[str] = Field(default=None, description="Write down all the pros inside a list")
    cons: list[str] = Field(default=None, description="Write down all the cons inside a list")
    reviewer_name: str = Field(default=None, description="Write the name of the reviewer")

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it's an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning fast—whether I'm gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.   The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.   However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung's One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.""")

print(result)
print(result.key_themes)
print(result.summary)
print(result.sentiment)
print(result.pros)
print(result.cons)
print(result.reviewer_name) #Reviwer is not given in the text and thus the code will throw an error when i try to print the reviwer name


