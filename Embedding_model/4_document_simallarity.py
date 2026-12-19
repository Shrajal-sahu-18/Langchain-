from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

emedding = OpenAIEmbeddings(model = 'text-embedding-3-large',dimension = 300)
