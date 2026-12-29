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