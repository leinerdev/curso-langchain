import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="google/gemini-2.5-flash",  # cualquier modelo de https://openrouter.ai/models
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
    temperature=0.1,
)

pregunta = "Quien fue el ultimo campeon mundial?"

respuesta = llm.invoke(pregunta)

print(respuesta.content)
