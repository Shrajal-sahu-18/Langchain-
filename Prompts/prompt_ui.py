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

paper_input = st.selectbox("Select Reasearch Paper Name",["Select...","Attention is all you need 2017.","Bert: pre-trainning of deep Bidirectional Transformers","GPT-3:Language are few-Shot Learners","Diffusion Models Beat GANs on Image Synthesis"])

style_input = st.selectbox("Select Explanation Style",["Begineer-friendly","Technical","Code-Oriented","Mathametical"])

length_input = st.selectbox("Select Explanation Length",["Short (1-2 paragraph)","Medium(3-5 Paragraph)","Long (detailed Explanation)"])

template = load_prompt('template.json')

if st.button('Summarize'):
    chain = template | model
    result = chain.invoke({ 
        'paper_input': paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    # result = model.invoke(prompt.to_string())
    st.write(result.content)