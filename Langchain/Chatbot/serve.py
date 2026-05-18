from fastapi import FastAPI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
import os
from langchain_community.llms import Ollama
from dotenv import load_dotenv
from langserve import add_routes

load_dotenv()
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGACHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"]= os.getenv("LANGCHAIN_PROJECT")

model=Ollama(model="gemma2:2b")

system_task="Translate to following language {language}"
promptTemplate=ChatPromptTemplate.from_messages(
    [
        ("system",system_task),
        ("user","{text}")
    ]
)

parser=StrOutputParser()

chain=promptTemplate|model|parser

## App defination
app=FastAPI(title="Langchain server",
            version="1.0",
            description="A simple langchain api server simulation")
add_routes(
    app,
    chain,
    path="/chain"
)

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)
