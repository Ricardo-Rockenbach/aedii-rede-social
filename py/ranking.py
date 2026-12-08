from heap import Heap

def top_seguidos(usuarios, seguidores, k):
    quantidade_por_usuario = [0] * (len(usuarios) + 1)  # +1 para lidar com IDs começando em 1

    for relacao in seguidores:
        seguido = int(relacao[1]) 
        quantidade_por_usuario[seguido] += 1

    heap = Heap()

    for usuario in usuarios:
        id_usuario = int(usuario[0])
        quantidade = quantidade_por_usuario[id_usuario]
        heap.inserir([id_usuario, quantidade])

    resultado = []

    while len(resultado) < k:
        maior = heap.remover_maximo()

        if maior is None:
            break

        resultado.append(maior)

    return resultado


def top_curtidos(posts, k):
    heap = Heap()

    posts_por_id = [None] * (len(posts) + 1)

    for post in posts:
        id_post = int(post[0])
        curtidas = int(post[3])

        heap.inserir([id_post, curtidas])
        posts_por_id[id_post] = post

    resultado = []

    while len(resultado) < k:
        maior = heap.remover_maximo()

        if maior is None:
            break

        id_post = maior[0]
        resultado.append(posts_por_id[id_post])

    return resultado


def calcular_engajamento(usuarios, seguidores, posts):
    quantidade_seguidores = [0] * (len(usuarios) + 1)
    total_curtidas = [0] * (len(usuarios) + 1)

    # Conta os seguidores de cada usuário
    for relacao in seguidores:
        seguido = int(relacao[1])
        quantidade_seguidores[seguido] += 1

    # Soma as curtidas dos posts de cada usuário
    for post in posts:
        autor = int(post[1])
        curtidas = int(post[3])
        total_curtidas[autor] += curtidas

    ranking = []

    # Calcula o engajamento de cada usuário
    for usuario in usuarios:
        id_usuario = int(usuario[0])
        nome_usuario = usuario[1]
        nome = usuario[2]

        seguidores_usuario = quantidade_seguidores[id_usuario]
        curtidas_usuario = total_curtidas[id_usuario]

        # O engajamento considera cada seguidor com peso 2, somado às curtidas dos posts
        engajamento = (seguidores_usuario * 2) + curtidas_usuario

        ranking.append([
            id_usuario,
            nome_usuario,
            nome,
            seguidores_usuario,
            curtidas_usuario,
            engajamento
        ])

    return ranking


def merge_sort(ranking):
    if len(ranking) <= 1:
        return ranking

    # Divide o ranking em duas partes, ordena cada uma e depois reúne os resultados.
    meio = len(ranking) // 2

    esquerda = merge_sort(ranking[:meio])
    direita = merge_sort(ranking[meio:])

    return intercalar(esquerda, direita)


def intercalar(esquerda, direita):
    resultado = []
    posicao_esquerda = 0
    posicao_direita = 0

    while (posicao_esquerda < len(esquerda)
           and posicao_direita < len(direita)):

        usuario_esquerda = esquerda[posicao_esquerda]
        usuario_direita = direita[posicao_direita]

        # Primeiro vem quem tem maior engajamento
        # uando há empate, usamos a ordem alfabética do nome de usuário
        if (usuario_esquerda[5] > usuario_direita[5]
                or (usuario_esquerda[5] == usuario_direita[5]
                    and usuario_esquerda[1] <= usuario_direita[1])):

            resultado.append(usuario_esquerda)
            posicao_esquerda += 1

        else:
            resultado.append(usuario_direita)
            posicao_direita += 1

    while posicao_esquerda < len(esquerda):
        resultado.append(esquerda[posicao_esquerda])
        posicao_esquerda += 1

    while posicao_direita < len(direita):
        resultado.append(direita[posicao_direita])
        posicao_direita += 1

    return resultado


def gerar_ranking(usuarios, seguidores, posts, limite=20):
    ranking = calcular_engajamento(usuarios, seguidores, posts)
    ranking_ordenado = merge_sort(ranking)

    return ranking_ordenado[:limite]
