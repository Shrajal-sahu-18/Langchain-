from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
from langchain_core.prompts import PromptTemplate,load_prompt

load_dotenv()

@st.cache_resource
def load_model():
    llm = HuggingFacePipeline.from_model_id(
        model_id= "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        task = "text-generation",
        pipeline_kwargs= dict(
            temperature = 0.5,
            max_new_tokens = 1000,
            return_full_text = False
            
        )

    )

    model = ChatHuggingFace(llm = llm)
    return model

model = load_model()


st.header('Reasearch Tool')