from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

embedding = OpenAIEmbeddings(model = "text-embedding-3-large",dimension = 32)

documents = [
    "delhi is the capital of india.",
    "bhopal is the capital of madhya pradesh.",
    "Paris is the capital of france."

]


result = embedding.embed_documents(documents)
print(str(result))