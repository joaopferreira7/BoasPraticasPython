produtos = {
    "notebook": 4500,
    "mouse": 80,
    "teclado": 150
}

estoque = {
    "notebook": 5,
    "mouse": 20,
    "teclado": 8
}

def buscar_produto(nome_produto: str):
    nome = nome_produto.lower()
    if nome in produtos:
        return f"O preço do {nome} é R$ {produtos[nome]:.2f}"
    return f"Produto '{nome_produto}' não encontrado."

def verificar_estoque(nome_produto: str):
    nome = nome_produto.lower()
    if nome in estoque:
        quantidade = estoque[nome]
        if quantidade > 0:
            return f"Temos {quantidade} unidade(s) de {nome} em estoque."
        return f"O produto '{nome}' está sem estoque."
    return f"Produto '{nome_produto}' não encontrado no estoque."