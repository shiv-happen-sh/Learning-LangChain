#STATIC AND DYNAMIC PROMPT (Single Turn Stand Alone Queries)
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate, load_prompt
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = ChatGoogleGenerativeAI(model = 'gemini-3.5-flash-lite')

st.header('Research Tool!')

#STATIC PROMPT:

user_input = st.text_input('Enter your prompt')

if st.button('Summarize (STATIC PROMPT)'):
    result = model.invoke(user_input)
    if isinstance(result.content, list):
        st.write(result.content[0]['text'])
    else:
        st.write(result.content)

#DYNAMIC PROMPT:

paper_input = st.selectbox(
    "Select Research Paper Name", 
    [   
        "Select...",
        "Attention Is All You Need", 
        "BERT: Pre-training Of Deep Bidirectional Transformers", 
        "GPT-3: Language Models are Few-Shot Learners", 
        "Diffusion Models Beat GANs on Image Synthesis"
    ]
)

style_input = st.selectbox(
    "Select Explanation Style", 
    [    
        "Select...",
        "Beginner-Friendly",
        "Technical",
        "Code-Oriented",
        "Mathematical"
    ]
)

length_input = st.selectbox(
    "Select Explanation Length", 
    [
        "Select...",
        "Short (1 - 2 Paragraphs)",
        "Medium (3 - 5 Paragraphs)",
        "Long (detailed explanation)"
    ]
)

prompt_template = load_prompt('template.json')

# prompt = prompt_template.invoke (
#     {
#         'paper_input' : paper_input,
#         'style_input' : style_input,
#         'length_input' : length_input
#     }
# )

#instead of calling invoke to fill placeholder in prompt and then again invoke to call the model below,
#we can use chains to do both of these tasks using just one invoke

if st.button("Summarize (DYNAMIC PROMPT)"):
    chain = prompt_template | model
    result = chain.invoke({
        'paper_input': paper_input,
        'style_input': style_input,
        'length_input': length_input
    })
    if isinstance(result.content, list):
        st.write(result.content[0]['text'])
    else:
        st.write(result.content)




