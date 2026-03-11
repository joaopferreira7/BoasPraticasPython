eventos = []

def criar_evento(titulo: str, data: str):
    evento = {"titulo": titulo, "data": data}
    eventos.append(evento)
    return f"Evento '{titulo}' criado para {data}."

def listar_eventos():
    if not eventos:
        return "Nenhum evento cadastrado."
    lista = "\n".join([f"- {e['titulo']} em {e['data']}" for e in eventos])
    return f"Seus eventos:\n{lista}"