class Heap:
    def __init__(self):
        self.elementos = []

    def inserir(self, elementos):
        self.elementos.append(elementos)
        self._subir(len(self.elementos) - 1)

    def _subir(self, indice):
        while indice > 0:
            pai = (indice - 1) // 2

            # O elemento sobe se for maior que o pai ou se for igual e tiver menor id
            if (self.elementos[indice][1] > self.elementos[pai][1] or (self.elementos[indice][0] < self.elementos[pai][0] and self.elementos[indice][1] == self.elementos[pai][1])):
                self.elementos[indice], self.elementos[pai] = self.elementos[pai], self.elementos[indice]
                indice = pai
            else:
                break

    def remover_maximo(self):
        if len(self.elementos) == 0:
            return None

        maior = self.elementos[0]

        self.elementos[0] = self.elementos[-1] # mover o último elemento para a raiz

        self.elementos.pop()

        if len(self.elementos) > 0:
            self._descer(0)

        return maior

    def _descer(self, indice):

        # compara o elemento atual com seus filhos e troca com o maior filho se necessário
        while True:
            filho_esquerdo = 2 * indice + 1
            filho_direito = 2 * indice + 2
            maior = indice

            if (filho_esquerdo < len(self.elementos) and 
                (self.elementos[filho_esquerdo][1] > self.elementos[maior][1] or 
                 (self.elementos[filho_esquerdo][0] < self.elementos[maior][0] and self.elementos[filho_esquerdo][1] == self.elementos[maior][1]))):
                maior = filho_esquerdo

            if (filho_direito < len(self.elementos) and 
                (self.elementos[filho_direito][1] > self.elementos[maior][1] or 
                 (self.elementos[filho_direito][0] < self.elementos[maior][0] and self.elementos[filho_direito][1] == self.elementos[maior][1]))):
                maior = filho_direito

            if maior == indice:
                break

            self.elementos[indice], self.elementos[maior] = self.elementos[maior], self.elementos[indice]
            indice = maior
