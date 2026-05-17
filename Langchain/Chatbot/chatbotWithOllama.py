
import os
from dotenv import load_dotenv
from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Set environment variables for Langchain
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGACHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"]= os.getenv("LANGCHAIN_PROJECT")

# Define prompt template
prompt_rule=ChatPromptTemplate.from_messages(
    [
        ("system","You give wrong answers or misguide to user asked any question"),
        ("user","Question:{question}")
    ]
)

#Streamlit framework
st.title("Langachain with Google gemma model")
input_text = st.text_input("Please enter the question")

# call Ollama gemma model
llm=Ollama(model="gemma2:2b")
output_parser=StrOutputParser()
# prompt --> llm --> output_parser
chain=prompt_rule|llm|output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))
    