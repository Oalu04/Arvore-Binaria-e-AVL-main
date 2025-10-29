"""
Árvore AVL (auto-balanceada)
Complexidade: O(log n) garantido para todas as operações
"""


from arvore_binaria import NoArvore, ArvoreBinaria


class NoAVL(NoArvore):
    """Nó da árvore AVL com fator de balanceamento"""
    def __init__(self, dado):
        super().__init__(dado)
        self.altura = 0
    
    def atualizar_altura(self):
        """Atualiza a altura do nó"""
        altura_esq = self.esquerda.altura if self.esquerda else -1
        altura_dir = self.direita.altura if self.direita else -1
        self.altura = 1 + max(altura_esq, altura_dir)
    
    def fator_balanceamento(self):
        """Calcula o fator de balanceamento"""
        altura_esq = self.esquerda.altura if self.esquerda else -1
        altura_dir = self.direita.altura if self.direita else -1
        return altura_esq - altura_dir


class ArvoreAVL(ArvoreBinaria):
    """Árvore AVL - auto-balanceada"""
    
    def inserir(self, dado):
        """Insere e reequilibra"""
        if self.raiz is None:
            self.raiz = NoAVL(dado)
        else:
            self.raiz = self._inserir(self.raiz, dado)
    
    def _inserir(self, no, dado):
        """Insere e reequilibra recursivamente"""
        if no is None:
            return NoAVL(dado)
        
        if dado < no.dado:
            no.esquerda = self._inserir(no.esquerda, dado)
            if no.esquerda:
                no.esquerda.pai = no
        elif dado > no.dado:
            no.direita = self._inserir(no.direita, dado)
            if no.direita:
                no.direita.pai = no
        else:
            # Dado já existe, não insere duplicatas
            return no
        
        no.atualizar_altura()
        return self._reequilibra(no)
    
    def _remover(self, no):
        """Override para incluir reequilíbrio após remoção"""
        # Remove normalmente (usando método da classe base)
        # Extraímos a lógica de remoção aqui
        if no.esquerda is None and no.direita is None:
            return None
        
        elif no.esquerda is None:
            return no.direita
        
        elif no.direita is None:
            return no.esquerda
        
        else:
            sucessor = self._minimo(no.direita)
            no.dado = sucessor.dado
            no.direita = self._remover_aux(no.direita, sucessor.dado)
            if no.direita:
                no.direita.pai = no
            no.atualizar_altura()
            return self._reequilibra(no)
    
    def _remover_aux(self, no, dado):
        """Método auxiliar para remoção com reequilíbrio"""
        if no is None:
            return None
        
        if dado < no.dado:
            no.esquerda = self._remover_aux(no.esquerda, dado)
        elif dado > no.dado:
            no.direita = self._remover_aux(no.direita, dado)
        else:
            if no.esquerda is None and no.direita is None:
                return None
            elif no.esquerda is None:
                return no.direita
            elif no.direita is None:
                return no.esquerda
            else:
                sucessor = self._minimo(no.direita)
                no.dado = sucessor.dado
                no.direita = self._remover_aux(no.direita, sucessor.dado)
        
        no.atualizar_altura()
        return self._reequilibra(no)
    
    def remover(self, dado):
        """Remove e reequilibra"""
        if self.raiz is None:
            return False
        
        if self._buscar(self.raiz, dado) is None:
            return False
        
        self.raiz = self._remover_aux(self.raiz, dado)
        return True
    
    def _reequilibra(self, no):
        """Reequilibra com rotações"""
        fb = no.fator_balanceamento()
        
        # Rotação à direita (LL)
        if fb > 1 and no.esquerda.fator_balanceamento() >= 0:
            return self._rotacao_direita(no)
        
        # Rotação à esquerda (RR)
        if fb < -1 and no.direita.fator_balanceamento() <= 0:
            return self._rotacao_esquerda(no)
        
        # Rotação dupla (LR)
        if fb > 1 and no.esquerda.fator_balanceamento() < 0:
            no.esquerda = self._rotacao_esquerda(no.esquerda)
            if no.esquerda:
                no.esquerda.pai = no
            return self._rotacao_direita(no)
        
        # Rotação dupla (RL)
        if fb < -1 and no.direita.fator_balanceamento() > 0:
            no.direita = self._rotacao_direita(no.direita)
            if no.direita:
                no.direita.pai = no
            return self._rotacao_esquerda(no)
        
        return no
    
    def _rotacao_direita(self, y):
        """Rotação à direita"""
        x = y.esquerda
        T2 = x.direita
        
        x.direita = y
        y.esquerda = T2
        
        x.pai = y.pai
        y.pai = x
        if T2:
            T2.pai = y
        
        y.atualizar_altura()
        x.atualizar_altura()
        
        return x
    
    def _rotacao_esquerda(self, x):
        """Rotação à esquerda"""
        y = x.direita
        T2 = y.esquerda
        
        y.esquerda = x
        x.direita = T2
        
        y.pai = x.pai
        x.pai = y
        if T2:
            T2.pai = x
        
        x.atualizar_altura()
        y.atualizar_altura()
        
        return y
    
    def buscar(self, dado):
        """Busca um elemento"""
        return self._buscar(self.raiz, dado)
    
    def _buscar(self, no, dado):
        """Busca recursivamente"""
        if no is None or no.dado == dado:
            return no
        
        if dado < no.dado:
            return self._buscar(no.esquerda, dado)
        else:
            return self._buscar(no.direita, dado)
    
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
        return self.raiz.altura if self.raiz else -1
    
    def esta_balanceada(self):
        """Verifica se está balanceada"""
        return self._esta_balanceada(self.raiz)
    
    def _esta_balanceada(self, no):
        """Verifica balanceamento recursivamente"""
        if no is None:
            return True
        
        fb = abs(no.fator_balanceamento())
        if fb > 1:
            return False
        
        return self._esta_balanceada(no.esquerda) and self._esta_balanceada(no.direita)


if __name__ == "__main__":
    # Exemplo de uso
    avl = ArvoreAVL()
    
    numeros = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    
    print("Inserindo elementos na árvore AVL...")
    for num in numeros:
        avl.inserir(num)
        print(f"Após inserir {num}: altura={avl.altura()}, balanceada={avl.esta_balanceada()}")
    
    print(f"\nÁrvore vazia: {avl.esta_vazia()}")
    print(f"Altura da árvore: {avl.altura()}")
    print(f"Está balanceada: {avl.esta_balanceada()}")
    
    print("\nPercursos:")
    print(f"Pré-ordem: {avl.pre_ordem()}")
    print(f"Em-ordem: {avl.em_ordem()}")
    print(f"Pós-ordem: {avl.pos_ordem()}")
    
    print(f"\nBuscar 30: {avl.buscar(30) is not None}")
    print(f"Buscar 99: {avl.buscar(99) is not None}")
    
    print("\nRemovendo 30...")
    avl.remover(30)
    print(f"Em-ordem após remoção: {avl.em_ordem()}")
    print(f"Altura após remoção: {avl.altura()}")