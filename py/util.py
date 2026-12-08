import json

def validar_argumentos_extras(argumentos):

    if not argumentos:
        return False    # Nenhum argumento extra fornecido, não é inválido

    if argumentos == ["--json"]:
        return True  # argumento correto fornecido

    print("Erro: Argumento inválido. Use --json para saída em formato JSON.")
    return None # para indicar que encontrou um argumento invalido