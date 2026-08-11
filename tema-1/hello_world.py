import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",  # cualquier modelo de https://openrouter.ai/models
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
    temperature=0.1,
)

pregunta = "Quien fue el ultimo campeon mundial?"

respuesta = llm.invoke(pregunta)

print(respuesta.content)
