"""
Árvore Binária de Busca (BST)
Complexidade: O(h) pior caso para inserção, busca e remoção
"""



class NoArvore:
    """Nó da árvore binária"""
    def __init__(self, dado):
        self.dado = dado
        self.esquerda = None
        self.direita = None
        self.pai = None


class ArvoreBinaria:
    """Árvore Binária de Busca"""
    
    def __init__(self):
        self.raiz = None
    
    def inserir(self, dado):
        """Insere um elemento na árvore"""
        if self.raiz is None:
            self.raiz = NoArvore(dado)
        else:
            self._inserir(self.raiz, dado)
    
    def _inserir(self, no, dado):
        """Insere recursivamente"""
        if dado < no.dado:
            if no.esquerda is None:
                no.esquerda = NoArvore(dado)
                no.esquerda.pai = no
            else:
                self._inserir(no.esquerda, dado)
        elif dado > no.dado:
            if no.direita is None:
                no.direita = NoArvore(dado)
                no.direita.pai = no
            else:
                self._inserir(no.direita, dado)
    
    def buscar(self, dado):
        """Busca um elemento na árvore"""
        return self._buscar(self.raiz, dado)
    
    def _buscar(self, no, dado):
        """Busca recursivamente"""
        if no is None or no.dado == dado:
            return no
        
        if dado < no.dado:
            return self._buscar(no.esquerda, dado)
        else:
            return self._buscar(no.direita, dado)
    
    def remover(self, dado):
        """Remove um elemento da árvore"""
        no = self.buscar(dado)
        if no is None:
            return False
        
        self._remover(no)
        return True
    
    def _remover(self, no):
        """Remove o nó"""
        if no.esquerda is None and no.direita is None:
            if no.pai is None:
                self.raiz = None
            elif no.pai.esquerda == no:
                no.pai.esquerda = None
            else:
                no.pai.direita = None
        
        elif no.esquerda is None:
            if no.pai is None:
                self.raiz = no.direita
                no.direita.pai = None
            elif no.pai.esquerda == no:
                no.pai.esquerda = no.direita
                no.direita.pai = no.pai
            else:
                no.pai.direita = no.direita
                no.direita.pai = no.pai
        
        elif no.direita is None:
            if no.pai is None:
                self.raiz = no.esquerda
                no.esquerda.pai = None
            elif no.pai.esquerda == no:
                no.pai.esquerda = no.esquerda
                no.esquerda.pai = no.pai
            else:
                no.pai.direita = no.esquerda
                no.esquerda.pai = no.pai
        
        else:
            sucessor = self._minimo(no.direita)
            no.dado = sucessor.dado
            self._remover(sucessor)
    
    def _minimo(self, no):
        """Encontra o nó com menor valor na subárvore"""
        while no.esquerda is not None:
            no = no.esquerda
        return no
    
    def pre_ordem(self):
        """Percorre em pré-ordem: raiz, esquerda, direita"""
        resultado = []
        if self.raiz:
            self._pre_ordem(self.raiz, resultado)
        return resultado
    
    def _pre_ordem(self, no, resultado):
        """Auxiliar pré-ordem"""
        if no:
            resultado.append(no.dado)
            self._pre_ordem(no.esquerda, resultado)
            self._pre_ordem(no.direita, resultado)
    
    def em_ordem(self):
        """Percorre em ordem: esquerda, raiz, direita"""
        resultado = []
        if self.raiz:
            self._em_ordem(self.raiz, resultado)
        return resultado
    
    def _em_ordem(self, no, resultado):
        """Auxiliar em-ordem"""
        if no:
            self._em_ordem(no.esquerda, resultado)
            resultado.append(no.dado)
            self._em_ordem(no.direita, resultado)
    
    def pos_ordem(self):
        """Percorre em pós-ordem: esquerda, direita, raiz"""
        resultado = []
        if self.raiz:
            self._pos_ordem(self.raiz, resultado)
        return resultado
    
    def _pos_ordem(self, no, resultado):
        """Auxiliar pós-ordem"""
        if no:
            self._pos_ordem(no.esquerda, resultado)
            self._pos_ordem(no.direita, resultado)
            resultado.append(no.dado)
    
    def altura(self):
        """Retorna a altura da árvore"""
        return self._altura(self.raiz)
    
    def _altura(self, no):
        """Calcula altura recursivamente"""
        if no is None:
            return -1
        return 1 + max(self._altura(no.esquerda), self._altura(no.direita))
    
    def esta_vazia(self):
        """Verifica se a árvore está vazia"""
        return self.raiz is None
    
    def __str__(self):
        """Representação em string da árvore em-ordem"""
        return "[" + ", ".join(map(str, self.em_ordem())) + "]"


if __name__ == "__main__":
    # Exemplo de uso
    abb = ArvoreBinaria()
    
    numeros = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    
    print("Inserindo elementos na árvore binária...")
    for num in numeros:
        abb.inserir(num)
    
    print(f"\nÁrvore vazia: {abb.esta_vazia()}")
    print(f"Altura da árvore: {abb.altura()}")
    
    print("\nPercursos:")
    print(f"Pré-ordem: {abb.pre_ordem()}")
    print(f"Em-ordem: {abb.em_ordem()}")
    print(f"Pós-ordem: {abb.pos_ordem()}")
    
    print(f"\nBuscar 30: {abb.buscar(30) is not None}")
    print(f"Buscar 99: {abb.buscar(99) is not None}")
    
    print("\nRemovendo 30...")
    abb.remover(30)
    print(f"Em-ordem após remoção: {abb.em_ordem()}")