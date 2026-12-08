class NoArvore:
    def __init__(self, data, post):
        self.data = data
        self.posts = [post]

        self.altura = 1

        self.esquerda = None
        self.direita = None



class ArvoreAVL:
    def __init__(self):
        self.raiz = None

    def altura(self, no):
        if no is None:
            return 0
        
        return no.altura

    def fator_balanceamento(self, no):
        if no is None:
            return 0

        return self.altura(no.esquerda) - self.altura(no.direita) # Para calcular o fator de balanceamento. Formula é dada por FB = H esquerda - H direita

    def atualizar_altura(self,no):
        altura_esquerda = self.altura(no.esquerda)
        altura_direita = self.altura(no.direita)

        no.altura = 1 + max(altura_esquerda, altura_direita)

    def rotacao_direita(self, y):

        # Na rotaca a direita =, o filho esquerdo sobe e o nó atual passa para a sua direita
        x = y.esquerda
        auxiliar = x.direita

        x.direita = y
        y.esquerda = auxiliar

        self.atualizar_altura(y)
        self.atualizar_altura(x)

        return x

    def rotacao_esquerda(self, x):
        y = x.direita
        auxiliar = y.esquerda

        y.esquerda = x
        x.direita = auxiliar

        self.atualizar_altura(x)
        self.atualizar_altura(y)

        return y

    def balancear(self, no):
        fator = self.fator_balanceamento(no)

        if fator > 1 and self.fator_balanceamento(no.esquerda) >= 0:
            return self.rotacao_direita(no) # caso de rotação simples à direita (LL)

        if fator > 1 and self.fator_balanceamento(no.esquerda) < 0:
            no.esquerda = self.rotacao_esquerda(no.esquerda)
            return self.rotacao_direita(no) # caso de rotação dupla à direita (LR)

        if fator < -1 and self.fator_balanceamento(no.direita) <= 0:
            return self.rotacao_esquerda(no) # caso de rotação simples à esquerda (RR)

        if fator < -1 and self.fator_balanceamento(no.direita) > 0:
            no.direita = self.rotacao_direita(no.direita)
            return self.rotacao_esquerda(no) # caso de rotação dupla à esquerda (RL)

        return no

    def inserir(self,post):
        self.raiz = self._inserir(self.raiz, post)

    def _inserir(self, no, post):
        data = post[2]

        if no is None:
            return NoArvore(data, post)

        if data < no.data:
            no.esquerda = self._inserir(no.esquerda, post) #inserir a esquerda

        elif data > no.data:
            no.direita = self._inserir(no.direita, post) # Inserir a direita

        else:
            # Quando a data já existe, adiciona o post à lista de posts do nó existente
            no.posts.append(post) # Se a data já existir, adiciona o post à lista de posts do nó existente
            return no

        self.atualizar_altura(no)

        return self.balancear(no)

    def buscar_intervalo(self, data_inicio, data_fim):
        resultados = []

        self._buscar_intervalo(self.raiz, data_inicio, data_fim, resultados)

        return resultados

    def _buscar_intervalo(self, no, data_inicio, data_fim, resultados):

        if no is None:
            return

        # Se a data de início for menor ou igual à data do nó atual, busca na subárvore esquerda
        if data_inicio <= no.data:
            self._buscar_intervalo(no.esquerda, data_inicio, data_fim, resultados) # Busca a esquerda se a data de início for menor ou igual à data do nó atual

        # Se a data do nó atual estiver dentro do intervalo, adiciona os posts do nó atual à lista de resultados
        if data_inicio <= no.data <= data_fim:
            for post in no.posts:
                resultados.append(post) # Verifica se a data esta no intervalo e adiciona os posts do nó atual à lista de resultados

        # Se a data de fim for maior que a data do nó atual, busca na subárvore direita
        if data_fim > no.data:
            self._buscar_intervalo(no.direita, data_inicio, data_fim, resultados) # Busca a direita se a data de fim for maior que a data do nó atual