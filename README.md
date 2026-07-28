# Refactorización a LCEL Asíncrono

Script que arma una cadena LCEL (`ChatPromptTemplate → modelo → StrOutputParser`)
y la ejecuta de forma asíncrona para responder preguntas sobre mundiales de
fútbol.

## Requisitos

- Python 3.9+
- Una API key de Google Gemini (o de OpenAI, si preferís usar `ChatOpenAI`)

## Instalación

```bash
python -m venv venv
source venv/bin/activate      # En Windows: venv\Scripts\activate

pip install -r requirements.txt
```

## Configuración

Creá un archivo `.env` en la raíz del proyecto con:

```
MODEL_NAME=gemini-1.5-flash
GOOGLE_API_KEY=tu-api-key-aqui
```

## Ejecución

```bash
python main.py
```

El script le pregunta al modelo por los campeones, goleadores y asistidores
de los mundiales desde 1930, y va a imprimir en consola la respuesta en
texto plano.

## ¿Cómo cambio la pregunta?

Editá la variable `pregunta` en `main.py`:

```python
pregunta = "tu pregunta acá"
```

## Estructura de la cadena

```python
chain = prompt | model | parser
resultado = await chain.ainvoke({"texto": pregunta})
```

- **`prompt`**: `ChatPromptTemplate` con roles `system` (define el contexto:
  analista de fútbol) y `human` (recibe la variable `{texto}`).
- **`model`**: `ChatGoogleGenerativeAI`, configurado con `temperature=0`.
- **`parser`**: `StrOutputParser()`, devuelve texto plano en vez de un
  objeto `AIMessage`.

## Notas

- El repo usa Google Gemini porque es la API key disponible para testear.
  Si tenés una key de OpenAI o Anthropic, alcanza con reemplazar la
  inicialización del modelo por `ChatOpenAI(...)` o `ChatAnthropic(...)`.
- `.env` está en `.gitignore`: no subas tu API key al repositorio.
