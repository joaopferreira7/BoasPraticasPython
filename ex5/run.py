import os
import json
from groq import Groq
from ex5_tools import buscar_produto, verificar_estoque
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

tools = [
    {
        "type": "function",
        "function": {
            "name": "buscar_produto",
            "description": "Busca o preço de um produto pelo nome",
            "parameters": {
                "type": "object",
                "properties": {
                    "nome_produto": {
                        "type": "string",
                        "description": "Nome do produto a ser consultado"
                    }
                },
                "required": ["nome_produto"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "verificar_estoque",
            "description": "Verifica a quantidade disponível de um produto no estoque",
            "parameters": {
                "type": "object",
                "properties": {
                    "nome_produto": {
                        "type": "string",
                        "description": "Nome do produto a verificar no estoque"
                    }
                },
                "required": ["nome_produto"]
            }
        }
    }
]

def perguntar(pergunta: str):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Você é um assistente de loja. Use buscar_produto para perguntas sobre preço e verificar_estoque para perguntas sobre quantidade ou disponibilidade em estoque."},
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

        if tool_name == "buscar_produto":
            return buscar_produto(**args)
        if tool_name == "verificar_estoque":
            return verificar_estoque(**args)

    return message.content

pergunta = input("Digite sua pergunta: ")
print(f"Resultado: {perguntar(pergunta)}")