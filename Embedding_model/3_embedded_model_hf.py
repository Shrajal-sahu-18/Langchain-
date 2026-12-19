from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2",model_kwargs = {"device": "cuda"})

documents = [
    "delhi is the capital of india.",
    "bhopal is the capital of madhya pradesh.",
    "Paris is the capital of france."

]

vector = embedding.embed_documents(documents)
print(str(vector))
