def buscar_produto(nome_produto: str):
    produtos = {
        "notebook": 4500,
        "mouse": 80,
        "teclado": 150
    }

    nome = nome_produto.lower()
    if nome in produtos:
        return f"O preço do {nome} é R$ {produtos[nome]:.2f}"
    return f"Produto '{nome_produto}' não encontrado."