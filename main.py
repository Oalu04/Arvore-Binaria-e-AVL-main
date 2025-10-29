"""
main.py
Sistema de Navegação de Rotas e Dados Hierárquicos

Interface de linha de comando para gerenciar:
- Cidades em árvore AVL
- Grafos de bairros e rotas de cada cidade
"""

from arvore_avl import ArvoreAVL
from grafo import Grafo
import sys


class Cidade:
    """Classe para representar uma cidade com seu grafo de bairros"""
    def __init__(self, nome, id_cidade):
        self.nome = nome
        self.id = id_cidade
        self.grafo = Grafo()  # Grafo de bairros e rotas
    
    def __lt__(self, other):
        return self.id < other.id
    
    def __gt__(self, other):
        return self.id > other.id
    
    def __eq__(self, other):
        return self.id == other.id
    
    def __str__(self):
        return f"{self.nome} (ID: {self.id})"
    
    def __repr__(self):
        return self.__str__()


class SistemaNavegacao:
    """Sistema principal de navegação de rotas"""
    
    def __init__(self):
        self.arvore_cidades = ArvoreAVL()  # Cidades organizadas por ID
        self.cidades_dict = {}  # Dicionário nome -> cidade
    
    def adicionar_cidade(self, nome, id_cidade):
        """Adiciona uma nova cidade"""
        if id_cidade in [c.id for c in self.listar_cidades()]:
            print(f"❌ Erro: Cidade com ID {id_cidade} já existe!")
            return False
        
        cidade = Cidade(nome, id_cidade)
        self.arvore_cidades.inserir(cidade)
        self.cidades_dict[nome] = cidade
        print(f"✅ Cidade '{nome}' (ID: {id_cidade}) adicionada com sucesso!")
        print(f"📊 Complexidade: O(log n) para inserção em AVL")
        return True
    
    def remover_cidade(self, nome):
        """Remove uma cidade"""
        if nome not in self.cidades_dict:
            print(f"❌ Erro: Cidade '{nome}' não encontrada!")
            return False
        
        cidade = self.cidades_dict[nome]
        self.arvore_cidades.remover(cidade)
        del self.cidades_dict[nome]
        print(f"✅ Cidade '{nome}' removida com sucesso!")
        print(f"📊 Complexidade: O(log n) para remoção em AVL")
        return True
    
    def buscar_cidade(self, nome):
        """Busca uma cidade por nome"""
        return self.cidades_dict.get(nome)
    
    def listar_cidades(self):
        """Lista todas as cidades"""
        return self.arvore_cidades.em_ordem()
    
    def exibir_percursos(self):
        """Exibe os percursos da árvore de cidades"""
        print("\n🌳 Percursos da Árvore de Cidades:")
        print(f"Altura da árvore: {self.arvore_cidades.altura()}")
        print(f"Está balanceada: {self.arvore_cidades.esta_balanceada()}")
        
        pre_ordem = self.arvore_cidades.pre_ordem()
        em_ordem = self.arvore_cidades.em_ordem()
        pos_ordem = self.arvore_cidades.pos_ordem()
        
        print(f"\n📋 Pré-ordem (raiz, esquerda, direita):")
        for cidade in pre_ordem:
            print(f"  - {cidade}")
        
        print(f"\n📋 Em-ordem (esquerda, raiz, direita):")
        for cidade in em_ordem:
            print(f"  - {cidade}")
        
        print(f"\n📋 Pós-ordem (esquerda, direita, raiz):")
        for cidade in pos_ordem:
            print(f"  - {cidade}")
        
        print(f"\n📊 Complexidade dos Percursos: O(n)")
    
    def adicionar_bairro(self, nome_cidade, nome_bairro):
        """Adiciona um bairro a uma cidade"""
        cidade = self.buscar_cidade(nome_cidade)
        if not cidade:
            print(f"❌ Erro: Cidade '{nome_cidade}' não encontrada!")
            return False
        
        cidade.grafo.adicionar_vertice(nome_bairro)
        print(f"✅ Bairro '{nome_bairro}' adicionado a '{nome_cidade}'!")
        return True
    
    def adicionar_rota(self, nome_cidade, bairro1, bairro2, distancia):
        """Adiciona uma rota entre dois bairros"""
        cidade = self.buscar_cidade(nome_cidade)
        if not cidade:
            print(f"❌ Erro: Cidade '{nome_cidade}' não encontrada!")
            return False
        
        cidade.grafo.adicionar_aresta(bairro1, bairro2, distancia)
        print(f"✅ Rota '{bairro1}' <-> '{bairro2}' ({distancia} km) adicionada em '{nome_cidade}'!")
        return True
    
    def exibir_grafo(self, nome_cidade):
        """Exibe o grafo de bairros de uma cidade"""
        cidade = self.buscar_cidade(nome_cidade)
        if not cidade:
            print(f"❌ Erro: Cidade '{nome_cidade}' não encontrada!")
            return
        
        print(f"\n🗺️  Grafo de Bairros de '{nome_cidade}':")
        print(cidade.grafo)
        print(f"\n📊 Vértices: {cidade.grafo.numero_vertices()}, Arestas: {cidade.grafo.numero_arestas()}")
    
    def bfs_cidade(self, nome_cidade, bairro_inicio):
        """Executa BFS no grafo de uma cidade"""
        cidade = self.buscar_cidade(nome_cidade)
        if not cidade:
            print(f"❌ Erro: Cidade '{nome_cidade}' não encontrada!")
            return
        
        print(f"\n🔍 BFS em '{nome_cidade}' a partir de '{bairro_inicio}':")
        resultado = cidade.grafo.bfs(bairro_inicio)
        print(f"Visitados: {' -> '.join(map(str, resultado['visitados']))}")
        print(f"Distâncias: {resultado['distancias']}")
        print(f"📊 Complexidade BFS: O(V + E)")
    
    def dfs_cidade(self, nome_cidade, bairro_inicio):
        """Executa DFS no grafo de uma cidade"""
        cidade = self.buscar_cidade(nome_cidade)
        if not cidade:
            print(f"❌ Erro: Cidade '{nome_cidade}' não encontrada!")
            return
        
        print(f"\n🔍 DFS em '{nome_cidade}' a partir de '{bairro_inicio}':")
        resultado = cidade.grafo.dfs(bairro_inicio)
        print(f"Visitados: {' -> '.join(map(str, resultado['visitados']))}")
        print(f"📊 Complexidade DFS: O(V + E)")
    
    def caminho_minimo_cidade(self, nome_cidade, bairro_origem, bairro_destino):
        """Encontra o caminho mínimo entre dois bairros"""
        cidade = self.buscar_cidade(nome_cidade)
        if not cidade:
            print(f"❌ Erro: Cidade '{nome_cidade}' não encontrada!")
            return
        
        print(f"\n🗺️  Caminho mínimo em '{nome_cidade}':")
        caminho = cidade.grafo.caminho_minimo(bairro_origem, bairro_destino)
        
        if caminho:
            print(f"  {bairro_origem} -> {bairro_destino}")
            print(f"  Caminho: {' -> '.join(caminho['caminho'])}")
            print(f"  Distância: {caminho['distancia']} km")
            print(f"📊 Complexidade Dijkstra: O(E log V)")
        else:
            print(f"❌ Não existe caminho entre '{bairro_origem}' e '{bairro_destino}'")


def exibir_menu():
    """Exibe o menu principal"""
    print("\n" + "="*60)
    print("  🧠 Sistema de Navegação de Rotas e Dados Hierárquicos")
    print("="*60)
    print("1.  Adicionar cidade")
    print("2.  Remover cidade")
    print("3.  Listar cidades")
    print("4.  Exibir percursos da árvore")
    print("5.  Adicionar bairro a uma cidade")
    print("6.  Adicionar rota entre bairros")
    print("7.  Exibir grafo de uma cidade")
    print("8.  Executar BFS em uma cidade")
    print("9.  Executar DFS em uma cidade")
    print("10. Encontrar caminho mínimo (Dijkstra)")
    print("11. Exibir complexidades")
    print("0.  Sair")
    print("="*60)


def exibir_complexidades():
    """Exibe a tabela de complexidades"""
    print("\n" + "="*60)
    print("  📊 Análises de Complexidade")
    print("="*60)
    print(f"{'Operação':<30} {'Estrutura':<20} {'Complexidade':<15}")
    print("-"*60)
    print(f"{'Inserção':<30} {'Árvore Binária':<20} {'O(h)'}")
    print(f"{'Inserção':<30} {'AVL':<20} {'O(log n)'}")
    print(f"{'Busca':<30} {'Árvore Binária':<20} {'O(h)'}")
    print(f"{'Busca':<30} {'AVL':<20} {'O(log n)'}")
    print(f"{'Remoção':<30} {'Árvore Binária':<20} {'O(h)'}")
    print(f"{'Remoção':<30} {'AVL':<20} {'O(log n)'}")
    print(f"{'Percursos':<30} {'Árvores':<20} {'O(n)'}")
    print(f"{'BFS (Busca em Largura)':<30} {'Grafo':<20} {'O(V + E)'}")
    print(f"{'DFS (Busca em Profundidade)':<30} {'Grafo':<20} {'O(V + E)'}")
    print(f"{'Caminho mínimo (Dijkstra)':<30} {'Grafo ponderado':<15} {'O(E log V)'}")
    print(f"{'Balanceamento AVL':<30} {'AVL':<20} {'O(log n)'}")
    print("="*60)


def main():
    """Função principal do programa"""
    sistema = SistemaNavegacao()
    
    print("Bem-vindo ao Sistema de Navegação de Rotas!")
    print("Este sistema integra Árvores AVL e Grafos.")
    
    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao == "0":
            print("\n👋 Obrigado por usar o sistema!")
            sys.exit(0)
        
        elif opcao == "1":
            nome = input("Nome da cidade: ").strip()
            try:
                id_cidade = int(input("ID da cidade: "))
                sistema.adicionar_cidade(nome, id_cidade)
            except ValueError:
                print("❌ ID deve ser um número inteiro!")
        
        elif opcao == "2":
            nome = input("Nome da cidade a remover: ").strip()
            sistema.remover_cidade(nome)
        
        elif opcao == "3":
            cidades = sistema.listar_cidades()
            if cidades:
                print("\n🏙️  Cidades cadastradas:")
                for cidade in cidades:
                    print(f"  - {cidade}")
            else:
                print("Nenhuma cidade cadastrada.")
        
        elif opcao == "4":
            if sistema.arvore_cidades.esta_vazia():
                print("Nenhuma cidade cadastrada.")
            else:
                sistema.exibir_percursos()
        
        elif opcao == "5":
            nome_cidade = input("Nome da cidade: ").strip()
            nome_bairro = input("Nome do bairro: ").strip()
            sistema.adicionar_bairro(nome_cidade, nome_bairro)
        
        elif opcao == "6":
            nome_cidade = input("Nome da cidade: ").strip()
            bairro1 = input("Primeiro bairro: ").strip()
            bairro2 = input("Segundo bairro: ").strip()
            try:
                distancia = float(input("Distância (km): "))
                sistema.adicionar_rota(nome_cidade, bairro1, bairro2, distancia)
            except ValueError:
                print("❌ Distância deve ser um número!")
        
        elif opcao == "7":
            nome_cidade = input("Nome da cidade: ").strip()
            sistema.exibir_grafo(nome_cidade)
        
        elif opcao == "8":
            nome_cidade = input("Nome da cidade: ").strip()
            bairro = input("Bairro inicial: ").strip()
            sistema.bfs_cidade(nome_cidade, bairro)
        
        elif opcao == "9":
            nome_cidade = input("Nome da cidade: ").strip()
            bairro = input("Bairro inicial: ").strip()
            sistema.dfs_cidade(nome_cidade, bairro)
        
        elif opcao == "10":
            nome_cidade = input("Nome da cidade: ").strip()
            origem = input("Bairro origem: ").strip()
            destino = input("Bairro destino: ").strip()
            sistema.caminho_minimo_cidade(nome_cidade, origem, destino)
        
        elif opcao == "11":
            exibir_complexidades()
        
        else:
            print("❌ Opção inválida!")
        
        input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    main()
