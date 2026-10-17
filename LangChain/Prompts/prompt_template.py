#STATIC AND DYNAMIC PROMPT 
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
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

# prompt_template = PromptTemplate(
#     template = """
#         Please summarize the research paper titled "{paper_input}" with the following specifications:
#         Explanation Style: {style_input}
#         Explanation Length: {length_input}
#         1. Mathematical Details:
#         - Include relevant mathematical equations if present in the paper.
#         - Explain the mathematical concepts using simple, intuitive code snippets where applicable.
#         2. Analogies:
#         - Use relatable analogies to simplify complex ideas.
#         If certain information is not available in the paper, respond with: 
#         "Insufficient information available" instead of guessing.
#         Ensure the summary is clear, accurate, and aligned with the provided style and length.
#     """,
#     input_variables = ['paper_input', 'style_input', 'length_input']
# )

#The above snippet was used earlier, it faces redundancy though, there should not be a need to mention input variables as a separate list
#The below is the new code which is supported by langchain

prompt_template = PromptTemplate.from_template(
    template = """
        Please summarize the research paper titled "{paper_input}" with the following specifications:
        Explanation Style: {style_input}
        Explanation Length: {length_input}
        1. Mathematical Details:
        - Include relevant mathematical equations if present in the paper.
        - Explain the mathematical concepts using simple, intuitive code snippets where applicable.
        2. Analogies:
        - Use relatable analogies to simplify complex ideas.
        If certain information is not available in the paper, respond with: 
        "Insufficient information available" instead of guessing.
        Ensure the summary is clear, accurate, and aligned with the provided style and length.
    """
)

prompt = prompt_template.invoke(
    {
        'paper_input' : paper_input,
        'style_input' : style_input,
        'length_input' : length_input
    }
)

if st.button("Summarize (DYNAMIC PROMPT)"):
    result = model.invoke(prompt)
    if isinstance(result.content, list):
        st.write(result.content[0]['text'])
    else:
        st.write(result.content)




