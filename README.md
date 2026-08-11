# Curso LangChain

Ejercicios prácticos de un curso de [LangChain](https://python.langchain.com/), usando [OpenRouter](https://openrouter.ai/) como proveedor de modelos (compatible con la API de OpenAI).

## Requisitos

- Python 3.13
- Una API key de [OpenRouter](https://openrouter.ai/keys)

## Instalación

```bash
python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

## Configuración

Copia la plantilla de variables de entorno y añade tu API key:

```bash
cp .env.template .env
```

```ini
# .env
OPENROUTER_API_KEY="sk-or-v1-..."
```

Cada script llama a `load_dotenv()` al arrancar, así que el `.env` se carga solo. No hace falta exportar nada a mano.

> El archivo `.env` está en `.gitignore`. No lo subas al repositorio.

## Contenido

### Tema 1 — Primeros pasos

| Archivo | Descripción |
|---|---|
| `tema-1/hello_world.py` | Invocación básica de un LLM con `ChatOpenAI` apuntando a OpenRouter. |
| `tema-1/hello_world_avanzado.py` | `PromptTemplate` + LCEL (`plantilla \| llm`) para componer una cadena. |
| `tema-1/hello_world_gemini.py` | Misma idea con `ChatGoogleGenerativeAI` (Gemini). |
| `tema-1/streamlit_chatbot.py` | Chatbot web con Streamlit: historial en `session_state`, respuesta en streaming, selector de modelo y slider de temperatura. |

## Ejecución

Scripts de consola:

```bash
python tema-1/hello_world.py
python tema-1/hello_world_avanzado.py
python tema-1/hello_world_gemini.py
```

Chatbot web:

```bash
streamlit run tema-1/streamlit_chatbot.py
```

Se abre en `http://localhost:8501`.

## Notas

- El modelo se define en cada script. Cualquier id de https://openrouter.ai/models sirve (ej. `openai/gpt-4o-mini`, `anthropic/claude-sonnet-4.5`).
- `hello_world_gemini.py` usa `langchain-google-genai` con la `base_url` de OpenRouter; si falla, usa `ChatOpenAI` con el modelo `google/gemini-2.5-flash`, o cambia a una API key de Google AI Studio directamente.
- En `streamlit_chatbot.py` el selector de modelos lista ids de OpenAI sin prefijo (`gpt-4o-mini`); para OpenRouter deben ir como `openai/gpt-4o-mini`.
