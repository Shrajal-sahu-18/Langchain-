from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
from langchain_core.prompts import PromptTemplate,load_prompt

load_dotenv()

@st.cache_resource
def load_model():
