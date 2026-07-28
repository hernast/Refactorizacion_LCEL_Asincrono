import asyncio
import logging
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI #no lo use porque no tengo api_key
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser


# ---------------------------------------------------------------------------
# Configuración inicial : Cargo las variables de entorno y logueo de errores
# ---------------------------------------------------------------------------
load_dotenv() 

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("Entregable clase 2 - Inicio proceso.")

# ---------------------------------------------------------------------------
# 1) Modelo (reutilizando la configuración de cliente LLM del Módulo 1,
#    ahora vía LangChain en lugar de SDK crudo). 
#    Utilizo Google porque tengo API KEY para testearlo.
# ---------------------------------------------------------------------------

model = ChatGoogleGenerativeAI(
    model=os.getenv("MODEL_NAME"),
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0
)

# ---------------------------------------------------------------------------
# 2) Defino el prompt correspondiente con "ChatPromptTemplate.From_mensajes" definiendo el
#    rol de System y Human como se solicita en el punto 4 de los criterios de aceptacion 
# ---------------------------------------------------------------------------

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Sos un analista de futbol especializado en mundiales de futbol"
            "tenes absolutamente toda la informacion acerca de estadisticas"
            "goleadores, mejores jugadores y asistidores en la historia"
            "das informacion precisa acerca de preguntas de esta indole.",
        ),
        ("human", "Texto a analizar:\n\n{texto}"),
    ]
)

# ---------------------------------------------------------------------------
# 3) Defino el parser con la salida del string como pide el enunciado.
# ---------------------------------------------------------------------------

parser = StrOutputParser()

# ---------------------------------------------------------------------------
# 4) Cadena LCEL solicitada en la solucion: prompt -> model -> parser 
# ---------------------------------------------------------------------------

chain = prompt | model | parser 

# ---------------------------------------------------------------------------
# Función pública asíncrona del pipeline
# ---------------------------------------------------------------------------

async def main(texto: str):
    """
    Ejecuto una funcion main utilizando el await y el aivoke que ejecuta la cadena "chain"
    """
    logger.info("Iniciando procesamiento (%d caracteres de entrada)...", len(texto))

    #Uso lo solicitado en el punto 2 del ejercicio utilizando await chain ainvoke para una ejecución Asincrona. 
    try:
        resultado = await chain.ainvoke(
            {
                "texto": texto,
            }
        )
    except Exception as exc:
        logger.error(
            "El pipeline falló, intente nuevamente: %s",
            exc,
        )
        raise

    return resultado


# ---------------------------------------------------------------------------
# Prueba con Texto Asincrona 
# ---------------------------------------------------------------------------

pregunta = (
        "Necesito que me pases quienes fueron los campeones de las copas"
        "del mundo desde 1930, los maximos goleadores en cada copa y los asistidores"
    )



if __name__ == "__main__":
    resultado = asyncio.run(main(pregunta))
    print(resultado)
