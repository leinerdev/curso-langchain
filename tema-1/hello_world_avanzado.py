import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",  # cualquier modelo de https://openrouter.ai/models
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
    temperature=0.1,
)

plantilla = PromptTemplate(
    input_variables=["nombre"],
    template="Saluda al usuario con su nombre. \nNombre del usuario: {nombre}\nAsistente: ",
)

chain = plantilla | llm

resultado = chain.invoke({"nombre": "Miguel"})

print(resultado.content)
