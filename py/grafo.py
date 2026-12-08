from heap import Heap

class Grafo:
    def __init__(self, quantidade_vertices):
        self.quantidade_vertices = quantidade_vertices
        self.adjacencia = [[] for _ in range(quantidade_vertices + 1)] # Cria a lista de listas, cada usuario tem sua propria lista de conexões

    def adicionar_aresta(self, seguidor, seguido):
        seguidor = int(seguidor)
        seguido = int(seguido)

        # Adiciona a aresta direcionada do seguidor para o seguido
        self.adjacencia[seguidor].append(seguido)  # Adiciona o usuário seguido à lista de conexões do seguidor


    def carregar_relacionamentos(self, seguidores):
        for relacao in seguidores:
            self.adicionar_aresta(relacao[0], relacao[1])

    def conexoes_usuario(self, usuario):
        usuario = int(usuario)
        return self.adjacencia[usuario]  # Retorna a lista de conexões do usuário especificado

    def contar_conexoes_comuns(self, usuario):
        usuario = int(usuario)

        contadores = [0] * (self.quantidade_vertices + 1)  # Lista auxiliar para contar conexões comuns

        conexoes = self.conexoes_usuario(usuario) # Para saber quem o usuario segue

        # Agora percorrer as conexoes de cada pessoa que ele segue
        for seguido in conexoes:
            conexoes_indiretas = self.conexoes_usuario(seguido)  

            for candidato in conexoes_indiretas:
                contadores[candidato] += 1  
        
        return contadores 

    def filtrar_candidatos(self, usuario, contadores):
        usuario = int(usuario)
        conexoes_usuario = self.conexoes_usuario(usuario)

        candidatos_filtrados = []

        for candidato, quantidade in enumerate(contadores):

            # Filtra os candidatos que têm conexões em comum, não são seguidos pelo usuário e não são o próprio usuário
            if quantidade > 0 and candidato not in conexoes_usuario and candidato != usuario:
                candidatos_filtrados.append([candidato, quantidade])

        return candidatos_filtrados

    def sugerir(self, usuario, k):
        usuario = int(usuario)
        k = int(k)

        contadores = self.contar_conexoes_comuns(usuario)

        candidatos = self.filtrar_candidatos(usuario, contadores)

        heap = Heap()

        # Insere os candidatos no heap para ordenar por quantidade de conexões em comum
        for candidato in candidatos:
            heap.inserir(candidato)

        sugestoes = []

        while len(sugestoes) < k:
            maior = heap.remover_maximo()

            if maior is None:
                break

            sugestoes.append(maior)

        return sugestoes

    def comunidades(self):
        visitados = [False] * (self.quantidade_vertices + 1) # Lista para marcar os usuários visitados

        adjacencia_nao_direcionada = [[] for _ in range(self.quantidade_vertices + 1)]

        # Onde acontece a transformação do grafo em não direcionado
        for usuario in range(1, self.quantidade_vertices + 1):
            for seguido in self.adjacencia[usuario]:
                adjacencia_nao_direcionada[usuario].append(seguido)
                adjacencia_nao_direcionada[seguido].append(usuario)

        comunidades = []

        # percorrer todos os usuarios 
        for usuario in range(1, self.quantidade_vertices + 1):
            if not visitados[usuario]:
                comunidade = []
                fila = [usuario]
                visitados[usuario] = True
                inicio = 0

                #BFS - Marcando os visitados para evitar visitar novamente e adicionando a comunidade
                while inicio < len(fila):
                    atual = fila[inicio]
                    inicio += 1
                    comunidade.append(atual)

                    for vizinho in adjacencia_nao_direcionada[atual]:
                        if not visitados[vizinho]:
                            visitados[vizinho] = True
                            fila.append(vizinho)

                comunidades.append(comunidade)

        # Ordenar as comunidades da nmaior para a menor 
        for posicao in range(1, len(comunidades)):
            atual = comunidades[posicao]

            indice = posicao - 1

            while indice >= 0 and len(comunidades[indice]) < len(atual):
                comunidades[indice + 1] = comunidades[indice]
                indice -= 1
            comunidades[indice + 1] = atual
            
        return comunidades

    def contar_isolados(self):
        possui_conexao = [False] * (self.quantidade_vertices + 1) # Lista para marcar se um usuário possui conexões

        for usuario in range(1, self.quantidade_vertices + 1):
             for seguido in self.adjacencia[usuario]:
                possui_conexao[usuario] = True
                possui_conexao[seguido] = True

        isolados = 0

        for usuario in range(1, self.quantidade_vertices + 1):
            if not possui_conexao[usuario]:
                isolados += 1

        return isolados
