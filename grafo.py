"""
Grafo com representação por lista de adjacência
Complexidade: BFS/DFS O(V+E), Dijkstra O(E log V)
"""

import heapq
from collections import deque, defaultdict


class Grafo:
    """Grafo não-direcionado ou direcionado usando lista de adjacência"""
    
    def __init__(self, direcionado=False):
        """Inicializa o grafo"""
        self.direcionado = direcionado
        self.vertices = {}  # {vértice: lista de adjacência}
        self.arestas = []    # Lista de arestas [(origem, destino, peso)]
    
    def adicionar_vertice(self, vertice):
        """Adiciona um vértice"""
        if vertice not in self.vertices:
            self.vertices[vertice] = []
    
    def adicionar_aresta(self, origem, destino, peso=1):
        """Adiciona uma aresta"""
        self.adicionar_vertice(origem)
        self.adicionar_vertice(destino)
        
        self.vertices[origem].append((destino, peso))
        self.arestas.append((origem, destino, peso))
        
        if not self.direcionado:
            self.vertices[destino].append((origem, peso))
    
    def vizinhos(self, vertice):
        """Retorna os vizinhos de um vértice"""
        return self.vertices.get(vertice, [])
    
    def bfs(self, inicio):
        """Busca em largura (BFS)"""
        if inicio not in self.vertices:
            return {'visitados': [], 'distancias': {}}
        
        fila = deque([inicio])
        visitados = [inicio]
        distancias = {inicio: 0}
        
        while fila:
            vertice = fila.popleft()
            
            for vizinho, peso in self.vizinhos(vertice):
                if vizinho not in visitados:
                    visitados.append(vizinho)
                    distancias[vizinho] = distancias[vertice] + peso
                    fila.append(vizinho)
        
        return {
            'visitados': visitados,
            'distancias': distancias
        }
    
    def dfs(self, inicio):
        """Busca em profundidade (DFS) - iterativa"""
        if inicio not in self.vertices:
            return {'visitados': []}
        
        pilha = deque([inicio])
        visitados = []
        
        while pilha:
            vertice = pilha.pop()
            
            if vertice not in visitados:
                visitados.append(vertice)
                
                for vizinho, _ in reversed(self.vizinhos(vertice)):
                    if vizinho not in visitados:
                        pilha.append(vizinho)
        
        return {'visitados': visitados}
    
    def dfs_recursivo(self, inicio):
        """
        Busca em Profundidade (Depth-First Search) - recursiva.
        
        Retorna um dicionário com:
        - 'visitados': ordem de visitação
        
        Complexidade: O(V + E)
        """
        visitados = []
        
        def _dfs(vertice):
            visitados.append(vertice)
            for vizinho, _ in self.vizinhos(vertice):
                if vizinho not in visitados:
                    _dfs(vizinho)
        
        if inicio in self.vertices:
            _dfs(inicio)
        
        return {'visitados': visitados}
    
    def dijkstra(self, inicio):
        """Algoritmo de Dijkstra para caminho mínimo"""
        if inicio not in self.vertices:
            return {'distancias': {}, 'caminhos': {}}
        
        distancias = {v: float('inf') for v in self.vertices}
        distancias[inicio] = 0
        
        heap = [(0, inicio)]
        processados = set()
        caminhos = {inicio: [inicio]}
        
        while heap:
            dist_atual, vertice = heapq.heappop(heap)
            
            if vertice in processados:
                continue
            
            processados.add(vertice)
            
            for vizinho, peso in self.vizinhos(vertice):
                nova_dist = distancias[vertice] + peso
                
                if nova_dist < distancias[vizinho]:
                    distancias[vizinho] = nova_dist
                    caminhos[vizinho] = caminhos[vertice] + [vizinho]
                    heapq.heappush(heap, (nova_dist, vizinho))
        
        return {
            'distancias': distancias,
            'caminhos': caminhos
        }
    
    def caminho_minimo(self, origem, destino):
        """Retorna o caminho mínimo entre dois vértices"""
        resultado = self.dijkstra(origem)
        
        if destino in resultado['caminhos']:
            return {
                'distancia': resultado['distancias'][destino],
                'caminho': resultado['caminhos'][destino]
            }
        else:
            return None
    
    def grau(self, vertice):
        """Retorna o grau de um vértice"""
        return len(self.vertices.get(vertice, []))
    
    def numero_vertices(self):
        """Retorna o número de vértices"""
        return len(self.vertices)
    
    def numero_arestas(self):
        """Retorna o número de arestas"""
        return len(self.arestas) if self.direcionado else len(self.arestas)
    
    def __str__(self):
        """Representação em string do grafo"""
        resultado = []
        resultado.append(f"Grafo ({'direcionado' if self.direcionado else 'não-direcionado'})\n")
        for vertice, vizinhos in self.vertices.items():
            resultado.append(f"{vertice}: {vizinhos}")
        return "\n".join(resultado)


if __name__ == "__main__":
    # Exemplo de uso
    print("=== Exemplo 1: Grafo Simples ===")
    g = Grafo()
    
    g.adicionar_aresta('A', 'B', 1)
    g.adicionar_aresta('A', 'C', 2)
    g.adicionar_aresta('B', 'D', 3)
    g.adicionar_aresta('C', 'D', 1)
    g.adicionar_aresta('C', 'E', 4)
    
    print(f"Grafo:\n{g}")
    print(f"\nNúmero de vértices: {g.numero_vertices()}")
    print(f"Número de arestas: {g.numero_arestas()}")
    
    print(f"\nGrau de A: {g.grau('A')}")
    print(f"Vizinhos de A: {g.vizinhos('A')}")
    
    print("\n--- BFS a partir de A ---")
    bfs_result = g.bfs('A')
    print(f"Visitados: {bfs_result['visitados']}")
    print(f"Distâncias: {bfs_result['distancias']}")
    
    print("\n--- DFS a partir de A ---")
    dfs_result = g.dfs('A')
    print(f"Visitados: {dfs_result['visitados']}")
    
    print("\n--- Dijkstra a partir de A ---")
    dijkstra_result = g.dijkstra('A')
    print(f"Distâncias: {dijkstra_result['distancias']}")
    print(f"Caminho para E: {dijkstra_result['caminhos'].get('E', 'N/A')}")
    
    print("\n--- Caminho mínimo A -> E ---")
    caminho = g.caminho_minimo('A', 'E')
    if caminho:
        print(f"Distância: {caminho['distancia']}")
        print(f"Caminho: {' -> '.join(caminho['caminho'])}")
    
    print("\n\n=== Exemplo 2: Grafo de Cidade ===")
    cidade = Grafo()
    
    # Bairros conectados com distâncias em km
    cidade.adicionar_aresta('Centro', 'Jardim Primavera', 5)
    cidade.adicionar_aresta('Centro', 'Vila Esperança', 3)
    cidade.adicionar_aresta('Jardim Primavera', 'Parque das Flores', 4)
    cidade.adicionar_aresta('Vila Esperança', 'Parque das Flores', 6)
    cidade.adicionar_aresta('Vila Esperança', 'Bairro Novo', 2)
    cidade.adicionar_aresta('Parque das Flores', 'Bairro Alto', 3)
    
    print(f"Grafo da cidade:\n{cidade}")
    
    print("\n--- Percursos na cidade ---")
    print("BFS (largura):")
    print(cidade.bfs('Centro')['visitados'])
    
    print("\nDFS (profundidade):")
    print(cidade.dfs('Centro')['visitados'])
    
    print("\n--- Distâncias do Centro ---")
    dijk = cidade.dijkstra('Centro')
    for bairro, dist in sorted(dijk['distancias'].items()):
        print(f"  {bairro}: {dist} km")
