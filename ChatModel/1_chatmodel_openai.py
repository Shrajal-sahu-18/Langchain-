from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model  = ChatOpenAI(model = 'free/gpt-6-luna',temperature=0,max_completion_tokens = 100)
result = embedding.embed_query("Delhi is capital of india")
print(str(result))