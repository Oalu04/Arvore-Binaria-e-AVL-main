"""
dsw_algorithm.py
Implementação do Algoritmo DSW (Day-Stout-Warren) para balanceamento de árvores

O algoritmo DSW converte qualquer BST em uma árvore balanceada (praticamente completa)
usando apenas rotações.

Complexidade: O(n)
- Fase 1 (criar backbone): O(n)
- Fase 2 (compensar/balancear): O(n)
Total: O(n)

Este algoritmo é útil para balancear árvores binárias degeneradas.
"""

from arvore_binaria import ArvoreBinaria, NoArvore


class NoDSW(NoArvore):
    """Nó para DSW com referência ao pai"""
    def __init__(self, dado):
        super().__init__(dado)
        self.pai = None


class ArvoreDSW(ArvoreBinaria):
    """
    Árvore Binária com algoritmo DSW para balanceamento
    
    O DSW é uma alternativa ao balanceamento automático da AVL.
    Enquanto AVL mantém balanceamento contínuo, DSW balanceia sob demanda.
    """
    
    def balancear_dsw(self):
        """
        Aplica o algoritmo DSW para balancear a árvore.
        
        Processo:
        1. Fase 1: Cria um "backbone" (cadeia de nós)
        2. Fase 2: Compensa recursivamente para criar árvore balanceada
        
        Complexidade: O(n)
        """
        if self.raiz is None or self._contar_nos() <= 1:
            return
        
        # Fase 1: Criar backbone (lista encadeada à direita)
        grandparent = None
        parent = self.raiz
        root = None
        
        while parent is not None:
            if parent.esquerda is not None:
                child = parent.esquerda
                # Rotação à direita
                parent.esquerda = child.direita
                child.direita = parent
                if grandparent is not None:
                    grandparent.direita = child
                else:
                    root = child
                parent = child
            else:
                grandparent = parent
                parent = parent.direita
        
        self.raiz = root
        
        # Fase 2: Compensar
        n = self._contar_nos()
        m = 1
        while m <= n:
            m = m << 1  # m *= 2
        m = m >> 1  # m /= 2
        
        current = self.raiz
        for _ in range(n - m):
            self._compensar_direita(current)
            if current is not None:
                current = current.direita
        
        while m > 1:
            m = m >> 1
            current = self.raiz
            for _ in range(m):
                self._compensar_direita(current)
                if current is not None:
                    current = current.direita
    
    def _compensar_direita(self, no):
        """Realiza uma rotação à esquerda"""
        if no is None or no.direita is None:
            return
        
        child = no.direita
        no.direita = child.esquerda
        child.esquerda = no
        no = child
    
    def pre_ordem(self):
        """Percorre a árvore em pré-ordem"""
        resultado = []
        if self.raiz:
            self._pre_ordem(self.raiz, resultado)
        return resultado
    
    def _pre_ordem(self, no, resultado):
        """Método auxiliar recursivo para pré-ordem"""
        if no:
            resultado.append(no.dado)
            self._pre_ordem(no.esquerda, resultado)
            self._pre_ordem(no.direita, resultado)
    
    def em_ordem(self):
        """Percorre a árvore em ordem"""
        resultado = []
        if self.raiz:
            self._em_ordem(self.raiz, resultado)
        return resultado
    
    def _em_ordem(self, no, resultado):
        """Método auxiliar recursivo para em-ordem"""
        if no:
            self._em_ordem(no.esquerda, resultado)
            resultado.append(no.dado)
            self._em_ordem(no.direita, resultado)
    
    def pos_ordem(self):
        """Percorre a árvore em pós-ordem"""
        resultado = []
        if self.raiz:
            self._pos_ordem(self.raiz, resultado)
        return resultado
    
    def _pos_ordem(self, no, resultado):
        """Método auxiliar recursivo para pós-ordem"""
        if no:
            self._pos_ordem(no.esquerda, resultado)
            self._pos_ordem(no.direita, resultado)
            resultado.append(no.dado)
    
    def altura(self):
        """Retorna a altura da árvore"""
        return self._altura(self.raiz)
    
    def _altura(self, no):
        """Método auxiliar recursivo para calcular altura"""
        if no is None:
            return -1
        return 1 + max(self._altura(no.esquerda), self._altura(no.direita))
    
    def _contar_nos(self):
        """Conta o número de nós na árvore"""
        return self._contar_nos_aux(self.raiz)
    
    def _contar_nos_aux(self, no):
        """Método auxiliar para contar nós"""
        if no is None:
            return 0
        return 1 + self._contar_nos_aux(no.esquerda) + self._contar_nos_aux(no.direita)


if __name__ == "__main__":
    # Exemplo de uso - Comparação DSW vs BST degenerada
    print("=== Exemplo: Balanceamento DSW vs Arvore Degenerada ===\n")
    
    # Árvore degenerada (lista encadeada)
    abb_degenerada = ArvoreDSW()
    numeros_ordenados = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    print("Inserindo numeros em ordem (cria arvore degenerada)...")
    for num in numeros_ordenados:
        abb_degenerada.inserir(num)
    
    print(f"Altura ANTES do DSW: {abb_degenerada.altura()}")
    print(f"Em-ordem: {abb_degenerada.em_ordem()}")
    print(f"Pre-ordem: {abb_degenerada.pre_ordem()}")
    
    # Salva os dados para comparação
    dados_antigos = abb_degenerada.em_ordem().copy()
    
    print("\nAplicando algoritmo DSW...")
    abb_degenerada.balancear_dsw()
    
    print(f"Altura DEPOIS do DSW: {abb_degenerada.altura()}")
    print(f"Em-ordem (mantem ordem): {abb_degenerada.em_ordem()}")
    print(f"Pre-ordem (balanceada): {abb_degenerada.pre_ordem()}")
    
    # Verifica se a ordem foi mantida
    dados_novos = abb_degenerada.em_ordem()
    if dados_antigos == dados_novos:
        print("\nSUCESSO: A ordem foi mantida apos o balanceamento!")
    
    # Árvore com dados aleatórios
    print("\n\n=== Exemplo: Dados Aleatorios ===")
    abb_aleatoria = ArvoreDSW()
    numeros_aleatorios = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    
    for num in numeros_aleatorios:
        abb_aleatoria.inserir(num)
    
    print(f"Altura ANTES do DSW: {abb_aleatoria.altura()}")
    print(f"Em-ordem: {abb_aleatoria.em_ordem()}")
    
    dados_antigos_2 = abb_aleatoria.em_ordem().copy()
    abb_aleatoria.balancear_dsw()
    
    print(f"Altura DEPOIS do DSW: {abb_aleatoria.altura()}")
    print(f"Em-ordem: {abb_aleatoria.em_ordem()}")
    print(f"Pre-ordem: {abb_aleatoria.pre_ordem()}")
    
    if dados_antigos_2 == abb_aleatoria.em_ordem():
        print("\nSUCESSO: A ordem foi mantida apos o balanceamento!")
    
    print("\nComplexidade DSW: O(n)")
    print("Vantagem: Balanceia arvores degeneradas em tempo linear")