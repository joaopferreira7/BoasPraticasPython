import os
import json
from groq import Groq
from ex7_tools import buscar_clima
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

tools = [
    {
        "type": "function",
        "function": {
            "name": "buscar_clima",
            "description": "Busca as condições climáticas de uma cidade",
            "parameters": {
                "type": "object",
                "properties": {
                    "cidade": {
                        "type": "string",
                        "description": "Nome da cidade para consultar o clima"
                    }
                },
                "required": ["cidade"]
            }
        }
    }
]

def perguntar(pergunta: str):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Você é um assistente meteorológico. Extraia o nome da cidade mencionada pelo usuário e use a função buscar_clima. Sempre passe o nome da cidade em letras minúsculas e sem acento."},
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

        if tool_name == "buscar_clima":
            return buscar_clima(**args)

    return message.content

pergunta = input("Digite sua pergunta: ")
print(f"Resultado: {perguntar(pergunta)}")