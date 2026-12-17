from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

embedding = OpenAIEmbeddings(model = "text-embedding-3-large",dimension = 32)