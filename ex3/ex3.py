import os
import json
from groq import Groq
from ex3_tools import celsius_para_fahrenheit, fahrenheit_para_celsius
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

tools = [
    {
        "type": "function",
        "function": {
            "name": "celsius_para_fahrenheit",
            "description": "Converte uma temperatura de Celsius para Fahrenheit",
            "parameters": {
                "type": "object",
                "properties": {
                    "celsius": {
                        "type": "number",
                        "description": "Temperatura em graus Celsius"
                    }
                },
                "required": ["celsius"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "fahrenheit_para_celsius",
            "description": "Converte uma temperatura de Fahrenheit para Celsius",
            "parameters": {
                "type": "object",
                "properties": {
                    "fahrenheit": {
                        "type": "number",
                        "description": "Temperatura em graus Fahrenheit"
                    }
                },
                "required": ["fahrenheit"]
            }
        }
    }
]

def perguntar(pergunta: str):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Você é um assistente que converte temperaturas. Decida qual função usar com base na pergunta do usuário."},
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

        if tool_name == "celsius_para_fahrenheit":
            return celsius_para_fahrenheit(**args)
        if tool_name == "fahrenheit_para_celsius":
            return fahrenheit_para_celsius(**args)

    return message.content

pergunta = input("Digite sua pergunta: ")
print(f"Resultado: {perguntar(pergunta)}")