import heapq

class Nodo:
    def __init__(self, nome, idade):
        # Guarda os dados da pessoa armazenada neste nó.
        self.nome = nome
        self.idade = idade
        # Aponta para os nós à esquerda e à direita na árvore.
        self.esquerda = None
        self.direita = None

class ArvoreBinariaBusca:
    def __init__(self):
        # O primeiro nó inserido será a raiz da árvore.
        self.raiz = None

    def inserir(self, nome, idade):
        # Cria um novo nó com o nome e a idade informados.
        novo = Nodo(nome, idade)

        if self.raiz is None:
            self.raiz = novo
            return

        # Começa a busca pela raiz até encontrar uma posição vazia.
        atual = self.raiz
        while True:
            # A idade é o critério principal e o nome é o critério secundário.
            chave_novo = (novo.idade, novo.nome)
            chave_atual = (atual.idade, atual.nome)

            if chave_novo < chave_atual:
                # Nomes ou idades menores são colocados à esquerda.
                if atual.esquerda is None:
                    atual.esquerda = novo
                    return
                atual = atual.esquerda
            else:
                # Nomes ou idades maiores/iguais são colocados à direita.
                if atual.direita is None:
                    atual.direita = novo
                    return
                atual = atual.direita

    def imprimir_nodo(self, nodo):
        # Exibe os dados de uma pessoa no formato do exercício.
        print(f"Nome: {nodo.nome:<10} - Idade: {nodo.idade}")

    def inorder(self):
        # Percorre primeiro a esquerda, depois o nó atual e por fim a direita.
        print("In Order:")

        def percorrer(nodo):
            if nodo is not None:
                percorrer(nodo.esquerda)
                self.imprimir_nodo(nodo)
                percorrer(nodo.direita)

        percorrer(self.raiz)
        print()

    def preorder(self):
        # Visita o nó atual antes de percorrer suas subárvores.
        print("Pre Order:")

        def percorrer(nodo):
            if nodo is not None:
                self.imprimir_nodo(nodo)
                percorrer(nodo.esquerda)
                percorrer(nodo.direita)

        percorrer(self.raiz)
        print()

    def postorder(self):
        # Visita os dois lados da árvore antes de imprimir o nó atual.
        print("Pos Order:")

        def percorrer(nodo):
            if nodo is not None:
                percorrer(nodo.esquerda)
                percorrer(nodo.direita)
                self.imprimir_nodo(nodo)

        percorrer(self.raiz)
        print()

    def decorder(self):
        # Percorre em ordem decrescente: direita, nó atual e esquerda.
        print("Dec Order:")

        def percorrer(nodo):
            if nodo is not None:
                percorrer(nodo.direita)
                self.imprimir_nodo(nodo)
                percorrer(nodo.esquerda)

        percorrer(self.raiz)
        print()

    def largura(self):
        # Percorre os nós por nível, do primeiro ao último.
        print("Largura:")
        if self.raiz is None:
            return

        # Heap mantém os nós em uma fila com sua posição de chegada.
        fila = []
        ordem = 0
        heapq.heappush(fila, (ordem, self.raiz))

        while fila:
            _, nodo = heapq.heappop(fila)
            self.imprimir_nodo(nodo)

            # Cada filho é adicionado ao final da fila durante o percurso.
            if nodo.esquerda is not None:
                ordem += 1
                heapq.heappush(fila, (ordem, nodo.esquerda))
            if nodo.direita is not None:
                ordem += 1
                heapq.heappush(fila, (ordem, nodo.direita))

        print()

# Cria uma árvore vazia para receber as pessoas abaixo.
arvore = ArvoreBinariaBusca()

# Lista com nomes e idades que serão inseridos na árvore.
pessoas = [
    ("Maria", 50),
    ("Pedro", 40),
    ("Luiz", 60),
    ("João", 20),
    ("Túlio", 40),
    ("Lucas", 55),
    ("Marcos", 70),
    ("Bruno", 33),
    ("Ana", 40),
    ("Clara", 25),
]

# Insere todas as pessoas uma por uma na árvore.
for nome, idade in pessoas:
    arvore.inserir(nome, idade)

# Mostra os percursos exigidos pelo exercício.
arvore.inorder()
arvore.preorder()
arvore.postorder()
arvore.decorder()
arvore.largura()
