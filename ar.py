class Node:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


class ArvoreBinaria:
    def __init__(self):
        self.raiz = None

    # ---------------- INSERÇÃO ----------------
    def inserir(self, valor):
        self.raiz = self._inserir(self.raiz, valor)

    def _inserir(self, no, valor):
        if no is None:
            return Node(valor)

        if valor < no.valor:
            no.esquerda = self._inserir(no.esquerda, valor)
        else:
            no.direita = self._inserir(no.direita, valor)

        return no

    # ---------------- BUSCA ----------------
    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, no, valor):
        if no is None:
            return False

        if valor == no.valor:
            return True
        elif valor < no.valor:
            return self._buscar(no.esquerda, valor)
        else:
            return self._buscar(no.direita, valor)

    # ---------------- REMOÇÃO ----------------
    def remover(self, valor):
        self.raiz = self._remover(self.raiz, valor)

    def _remover(self, no, valor):
        if no is None:
            return None

        if valor < no.valor:
            no.esquerda = self._remover(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._remover(no.direita, valor)
        else:
            # Caso 1: sem filho
            if no.esquerda is None and no.direita is None:
                return None

            # Caso 2: um filho
            if no.esquerda is None:
                return no.direita
            elif no.direita is None:
                return no.esquerda

            # Caso 3: dois filhos
            menor = self._min_valor(no.direita)
            no.valor = menor.valor
            no.direita = self._remover(no.direita, menor.valor)

        return no

    def _min_valor(self, no):
        atual = no
        while atual.esquerda:
            atual = atual.esquerda
        return atual

    # ---------------- PERCURSOS ----------------
    def em_ordem(self, no):
        if no:
            self.em_ordem(no.esquerda)
            print(no.valor, end=" ")
            self.em_ordem(no.direita)

    def pre_ordem(self, no):
        if no:
            print(no.valor, end=" ")
            self.pre_ordem(no.esquerda)
            self.pre_ordem(no.direita)

    def pos_ordem(self, no):
        if no:
            self.pos_ordem(no.esquerda)
            self.pos_ordem(no.direita)
            print(no.valor, end=" ")

    # ---------------- ALTURA ----------------
    def altura(self, no):
        if no is None:
            return -1
        return 1 + max(self.altura(no.esquerda), self.altura(no.direita))

    # ---------------- IMPRIMIR ÁRVORE ----------------
    def imprimir(self, no, nivel=0):
        if no is not None:
            self.imprimir(no.direita, nivel + 1)
            print("   " * nivel + str(no.valor))
            self.imprimir(no.esquerda, nivel + 1)


# ---------------- MAIN ----------------
if __name__ == "__main__":
    arvore = ArvoreBinaria()

    valores = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 55, 65, 75, 90]

    for v in valores:
        arvore.inserir(v)

    print("\n🌳 Árvore (visual):")
    arvore.imprimir(arvore.raiz)

    print("\n\n🔢 Em ordem:")
    arvore.em_ordem(arvore.raiz)

    print("\n\n🔍 Buscar 25:", arvore.buscar(25))
    print("🔍 Buscar 100:", arvore.buscar(100))

    print("\n📏 Altura:", arvore.altura(arvore.raiz))

    print("\n\n❌ Removendo 70...")
    arvore.remover(70)

    print("\n🌳 Árvore após remoção:")
    arvore.imprimir(arvore.raiz)