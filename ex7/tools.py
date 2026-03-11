def buscar_clima(cidade: str):
    clima = {
        "sao paulo": "24°C e nublado",
        "bauru": "30°C e ensolarado",
        "curitiba": "18°C e chuvoso"
    }

    nome = cidade.lower()
    if nome in clima:
        return f"O clima em {cidade.title()} agora é {clima[nome]}."
    return f"Cidade '{cidade}' não encontrada na base de dados."