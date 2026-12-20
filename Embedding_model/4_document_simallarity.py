from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

emedding = OpenAIEmbeddings(model = 'text-embedding-3-large',dimension = 300)

documents = [
    "virat kohli is an indian cricketer known for his agressive batting and leadership.",
    "ms dhoni is a former indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar,also known as the 'god of the cricket,holds many batting records.",
    "rohit sharma is known for his elegent batting and record-breaking double centuries.",
    "jasprit bumrah is an indian fast bowler known for his unorthodox action and vorkers."
]

query = 'tell me about virat kohli.'

doc_embeddings = emedding.embed_documents(documents) #5 Vector
query_embedding = emedding.embed_query(query) #1 Vector

scores = cosine_similarity([query_embedding],doc_embeddings)[0]
index,score = sorted(list(enumerate(scores)),key = lambda x:x[1])[-1]

print(query)
print(documents[index])
print("similarity score:",score)