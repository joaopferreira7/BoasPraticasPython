import os
import json
from groq import Groq
from ex6_tools import criar_evento, listar_eventos
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

tools = [
    {
        "type": "function",
        "function": {
            "name": "criar_evento",
            "description": "Cria um novo evento na agenda com título e data",
            "parameters": {
                "type": "object",
                "properties": {
                    "titulo": {
                        "type": "string",
                        "description": "Título ou nome do evento"
                    },
                    "data": {
                        "type": "string",
                        "description": "Data do evento, ex: amanhã, 20/06/2025"
                    }
                },
                "required": ["titulo", "data"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "listar_eventos",
            "description": "Lista todos os eventos cadastrados na agenda",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    }
]

def perguntar(pergunta: str):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Você é um assistente de agenda. Use criar_evento para cadastrar eventos e listar_eventos para mostrar todos os eventos."},
            {"role": "user", "content": pergunta}
        ],
        tools=tools,
        tool_choice="auto",
        temperature=0
    )

    message = response.choices[0].message

    if message.tool_calls:
        tool_call = message.tool_calls[0]
        tool_name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        print(f"Tool chamada: {tool_name}")
        print(f"Argumentos: {args}")

        if tool_name == "criar_evento":
            return criar_evento(**args)
        if tool_name == "listar_eventos":
            return listar_eventos()

    return message.content

while True:
    pergunta = input("\nDigite sua pergunta (ou 'sair' para encerrar): ")
    if pergunta.lower() == "sair":
        break
    print(f"Resultado: {perguntar(pergunta)}")