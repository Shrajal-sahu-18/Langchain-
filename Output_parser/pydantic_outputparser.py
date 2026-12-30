from langchain_core.output_parsers import PydanticOutputParser
from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field

load_dotenv()

#Define the model
llm = HuggingFaceEndpoint(
    repo_id = "google/lama-2-2b-it",
    task = "text-generation"
)

model = ChatHuggingFace(llm = llm)

class person(BaseModel):
    name : str = Field(description= 'Name of the person')
    age : int = Field(gt = 18,description='age of the person')
    city : str = Field(description='name of the city the person belongs to')

parser = PydanticOutputParser(pydantic_object=person)

template = PromptTemplate(
    template = 'Generate the name ,age and city of a fictionaol {place} person \n {format_instruction}',
    input_variables= ['place'],
    partial_variables= {'format_instruction':parser.get_format_instruction()}
)

chain = template | model | parser
result = chain.invoke({'place':"'indian"})
print(result)