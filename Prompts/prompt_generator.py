from langchain_core.prompts import PromptTemplate

# Template 
template = PromptTemplate(
    template="""
Please Summarize the reasearch paper tittled "{paper_input}" with the following spectifications:
Explanation Style: {style_input}
Explanation Length : {length_input}
1. mathematical details:
    - include relevant mathematical euations if present in the paper.
    Explain the mathematical concepts using simple, intutive code snippets where applicable.
2. Analysis:
    -use relatable analogies to simplify complex ideas.
If Certain information is not available in the papaer , respond with: "Insufficient information available" instead of guessing.

Ensure the summary is clear , accurate , and aligned with the providers style and length.


""",
input_variables =['paper_input','style_input','length_input']
)
template.save('template.json')