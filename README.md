# 🌳 Sistema de Navegação de Rotas e Dados Hierárquicos

## 📋 Descrição

Sistema completo em Python que integra **árvores de busca binária**, **árvores AVL** e **grafos**, desenvolvido para simular uma plataforma de gestão de cidades e rotas. O projeto explora estruturas de dados hierárquicas e de rede através de:

- ✨ Inserção, remoção e busca em árvores binárias e AVL
- 🌿 Percursos recursivos (pré-ordem, em-ordem, pós-ordem)
- ⚖️ Balanceamento de árvores (AVL e algoritmo DSW)
- 🗺️ Representação e busca em grafos (BFS e DFS)
- 📍 Cálculo de caminho mínimo (Dijkstra)

## 🏗️ Arquitetura

O sistema simula uma plataforma de gestão de cidades onde:

- Cada **cidade** é armazenada em uma **árvore AVL** (para manter acesso balanceado)
- Cada cidade contém um **grafo interno** representando seus bairros e conexões viárias
- O programa permite operações complexas de navegação e análise de rotas

## 📁 Módulos

### 1. `arvore_binaria.py`

Implementa uma **Árvore Binária de Busca (BST)** com:

- ✅ Inserção (`insert`)
- 🔍 Busca (`search`)
- 🗑️ Remoção (`remove`)
- 🔄 Percursos recursivos (`inorder`, `preorder`, `postorder`)

**Complexidade:**

- Inserção: O(h) - O(n) pior caso, O(log n) melhor caso
- Busca: O(h) - O(n) pior caso, O(log n) melhor caso
- Remoção: O(h)
- Percursos: O(n)

### 2. `arvore_avl.py`

Estende a BST implementando **Árvore AVL** com:

- ⚖️ Fatores de balanceamento
- 🔄 Rotações simples e duplas
- 🔧 Rebalanceamento automático

**Complexidade: O(log n)** garantido para todas as operações

### 3. `grafo.py`

Implementa **grafos** usando lista de adjacência com:

- 🔍 **BFS** (Busca em Largura)
- 🌊 **DFS** (Busca em Profundidade)
- 📍 **Dijkstra** (Caminho mínimo)

**Complexidade:**

- BFS/DFS: O(V + E)
- Dijkstra: O(E log V) usando heap

### 4. `dsw_algorithm.py`

Implementa o **Algoritmo DSW (Day-Stout-Warren)** para balanceamento manual:

- Transforma árvores degeneradas em árvores balanceadas
- Operação em duas fases: criação de backbone e compensação

**Complexidade: O(n)**

### 5. `main.py`

Interface de **linha de comando** para:

- 🏙️ Cadastrar/Remover cidades
- 📊 Mostrar percursos da árvore
- 🗺️ Criar e explorar grafos locais de cada cidade
- 📈 Exibir complexidades teóricas após cada operação

## 🚀 Como Usar

### Requisitos

- Python 3.7 ou superior
- Nenhuma dependência externa (apenas biblioteca padrão)

### Executar o Sistema

```bash
python main.py
```

### Exemplo de Uso

1. **Adicionar Cidades:**

   ```
   Escolha uma opção: 1
   Nome da cidade: São Paulo
   ID da cidade: 1
   ```

2. **Exibir Percursos:**

   ```
   Escolha uma opção: 4
   ```

3. **Adicionar Bairros e Rotas:**

   ```
   Escolha uma opção: 5
   Nome da cidade: São Paulo
   Nome do bairro: Centro

   Escolha uma opção: 6
   Nome da cidade: São Paulo
   Primeiro bairro: Centro
   Segundo bairro: Jardim Primavera
   Distância (km): 5.5
   ```

4. **Executar BFS/DFS:**

   ```
   Escolha uma opção: 8
   Nome da cidade: São Paulo
   Bairro inicial: Centro
   ```

5. **Encontrar Caminho Mínimo (Dijkstra):**
   ```
   Escolha uma opção: 10
   Nome da cidade: São Paulo
   Bairro origem: Centro
   Bairro destino: Jardim Primavera
   ```

### Executar Exemplos Individuais

```bash
# Árvore Binária
python arvore_binaria.py

# Árvore AVL
python arvore_avl.py

# Grafos
python grafo.py

# Algoritmo DSW
python dsw_algorithm.py
```

## 📊 Tabela de Complexidades

| Operação  | Estrutura       | Complexidade          |
| --------- | --------------- | --------------------- |
| Inserção  | Árvore Binária  | O(h) ≈ O(n) pior caso |
| Inserção  | AVL             | **O(log n)**          |
| Busca     | Árvore Binária  | O(h) ≈ O(n) pior caso |
| Busca     | AVL             | **O(log n)**          |
| Remoção   | Árvore Binária  | O(h) ≈ O(n) pior caso |
| Remoção   | AVL             | **O(log n)**          |
| Percursos | Árvores         | O(n)                  |
| BFS       | Grafo           | O(V + E)              |
| DFS       | Grafo           | O(V + E)              |
| Dijkstra  | Grafo ponderado | O(E log V)            |
| DSW       | Árvore Binária  | O(n)                  |

## 🧠 Aprendizados Envolvidos

### Conceitos Fundamentais

- ✨ **Recursividade** - Percursos e rotações
- 📐 **Análise Assintótica** - Notação Big O
- 🌳 **Estruturas Hierárquicas** - Árvores binárias e AVL
- 🕸️ **Estruturas de Rede** - Grafos e algoritmos de busca
- ⚖️ **Balanceamento** - AVL e DSW

### Comparações Práticas

- **BST vs AVL**: Trade-off entre simplicidade e balanceamento
- **BFS vs DFS**: Diferentes estratégias de exploração
- **Balanceamento Automático vs Manual**: AVL (contínuo) vs DSW (sob demanda)

## 🎯 Funcionalidades do Sistema

### Gerenciamento de Cidades

- ✅ Cadastrar cidades em árvore AVL balanceada
- ✅ Remover cidades com reequilíbrio automático
- ✅ Visualizar percursos (pré, em e pós-ordem)
- ✅ Análise de altura e balanceamento

### Gerenciamento de Rotas

- ✅ Adicionar bairros às cidades
- ✅ Criar conexões entre bairros com pesos (distâncias)
- ✅ Visualizar grafo completo de uma cidade

### Análise de Navegação

- ✅ Busca em Largura (BFS) - explora níveis
- ✅ Busca em Profundidade (DFS) - explora ramos
- ✅ Dijkstra - caminho mínimo ponderado

## 🔬 Desafio Extra: Algoritmo DSW

O algoritmo DSW foi implementado como desafio adicional para comparar diferentes abordagens de balanceamento:

- **AVL**: Balanceamento contínuo após cada inserção/remoção
- **DSW**: Balanceamento sob demanda, converte árvore degenerada em balanceada

**Uso do DSW:**

```python
from dsw_algorithm import ArvoreDSW

arvore = ArvoreDSW()
# ... inserções ...
arvore.balancear_dsw()  # Balanceia a árvore
```

## 📚 Referências

Este projeto foi baseado nos tópicos e bibliografias do plano de ensino:

- **CORMEN, T. H.** _Algoritmos: Teoria e Prática_
- **SZWARCFITER, J. L.; MARKEZON, L.** _Estruturas de Dados e Seus Algoritmos_
- **ZIVIANE, N.** _Projeto de Algoritmos: com Implementações em Java e C++_

## 📝 Estrutura de Arquivos

```
sistema-navegacao/
│
├── arvore_binaria.py      # Árvore Binária de Busca
├── arvore_avl.py          # Árvore AVL com balanceamento automático
├── grafo.py               # Implementação de grafos com BFS, DFS, Dijkstra
├── dsw_algorithm.py       # Algoritmo DSW para balanceamento manual
├── main.py                # Interface CLI principal
└── README.md              # Este arquivo
```

## 🎓 Objetivos Educacionais

Este projeto demonstra:

- Implementação de estruturas de dados clássicas
- Algoritmos de balanceamento de árvores
- Algoritmos de busca em grafos
- Análise de complexidade algorítmica
- Uso prático de Python para estruturas avançadas

## 🤝 Contribuições

Este é um projeto educacional desenvolvido para demonstrar conceitos fundamentais de Ciência da Computação. Sinta-se livre para:

- Experimentar diferentes configurações
- Adicionar novos algoritmos
- Criar visualizações
- Implementar testes automatizados

---

**Desenvolvido com ❤️ para fins educacionais**

_Integrando conceitos de árvores, grafos e algoritmos de busca em um sistema completo e funcional._
