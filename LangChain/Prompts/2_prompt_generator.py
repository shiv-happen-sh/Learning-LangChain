from langchain_core.prompts import PromptTemplate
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

prompt_template = PromptTemplate.from_template( #Here using .from_template is not necessary, it's recommended though because in previous version of langchain, using just PromptTemplate, requires you to give input_variables at last as a list for all the placeholders in the template.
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

prompt_template.save('template.json')