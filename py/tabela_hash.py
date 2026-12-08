class TabelaHash:
    def __init__(self, tamanho):
        self.tamanho = tamanho
        self.tabela = [None] * tamanho

    def calcular_hash(self,usuario):
        soma = 0
        for letra in usuario:
            soma += ord(letra)  # Calcula o valor ASCII de cada caractere e soma
        return soma % self.tamanho

    def inserir(self, registro):
        usuario = registro[1]
        indice = self.calcular_hash(usuario)

        for tentativa in range(self.tamanho):  # Tenta até o tamanho da tabela para evitar loop infinito
            if self.tabela[indice] is None:
                self.tabela[indice] = registro
                return
            
            indice = (indice + 1) % self.tamanho # Tenta o próximo índice (sondagem linear)

        print("Tabela hash cheia. Não foi possível inserir o registro.")

    def buscar(self, usuario):
        indice = self.calcular_hash(usuario)

        for tentativa in range(self.tamanho): 
            atual = self.tabela[indice]
            if atual is None:
                return None
            
            if atual [1] == usuario:
                return atual  # Retorna o registro completo do usuário encontrado
            
            indice = (indice + 1) % self.tamanho

        return None  # Usuário não encontrado na tabela





#teste inicial pra ver se a classe esta funcionando
#print(tabela.tamanho)  # Saída: 5
#print(tabela.tabela)   # Saída: [None, None, None, None, None]
