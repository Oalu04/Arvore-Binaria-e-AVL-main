# 🚀 Guia Rápido - Sistema de Navegação de Rotas

## Início Rápido

### Executar o Sistema Principal

```bash
python main.py
```

### Executar Exemplos Individuais

```bash
# Árvore Binária de Busca
python arvore_binaria.py

# Árvore AVL (balanceada)
python arvore_avl.py

# Grafos (BFS, DFS, Dijkstra)
python grafo.py

# Algoritmo DSW (balanceamento manual)
python dsw_algorithm.py
```

## Menu Principal

O sistema oferece as seguintes opções:

### Gerenciamento de Cidades

- **1. Adicionar cidade** - Insere cidade na árvore AVL
- **2. Remover cidade** - Remove cidade da árvore AVL
- **3. Listar cidades** - Mostra todas as cidades
- **4. Exibir percursos** - Visualiza percursos da árvore

### Gerenciamento de Rotas

- **5. Adicionar bairro** - Adiciona bairro a uma cidade
- **6. Adicionar rota** - Conecta bairros com distância
- **7. Exibir grafo** - Mostra o grafo de uma cidade

### Análise de Navegação

- **8. Executar BFS** - Busca em Largura
- **9. Executar DFS** - Busca em Profundidade
- **10. Encontrar caminho mínimo** - Algoritmo de Dijkstra
- **11. Exibir complexidades** - Tabela de complexidades O()

## Exemplo de Uso Completo

```
1. Adicionar cidade
   Nome: São Paulo
   ID: 1

2. Adicionar bairro
   Cidade: São Paulo
   Bairro: Centro

3. Adicionar rota
   Cidade: São Paulo
   Bairro1: Centro
   Bairro2: Jardim Primavera
   Distância: 5

4. Executar BFS
   Cidade: São Paulo
   Bairro inicial: Centro
```

## Estrutura de Arquivos

- `arvore_binaria.py` - BST básica
- `arvore_avl.py` - AVL com auto-balanceamento
- `grafo.py` - Grafos com BFS, DFS, Dijkstra
- `dsw_algorithm.py` - Balanceamento manual (DSW)
- `main.py` - Interface CLI principal

## Complexidades

| Operação      | Complexidade |
| ------------- | ------------ |
| Inserir (AVL) | O(log n)     |
| Buscar (AVL)  | O(log n)     |
| Remover (AVL) | O(log n)     |
| Percursos     | O(n)         |
| BFS           | O(V + E)     |
| DFS           | O(V + E)     |
| Dijkstra      | O(E log V)   |

## Dicas

1. **Teste com dados ordenados** para ver o balanceamento AVL
2. **Compare AVL vs BST** para entender o impacto do balanceamento
3. **Use grafos pequenos** inicialmente para visualizar BFS/DFS
4. **Experimente Dijkstra** com rotas ponderadas

## Troubleshooting

- **Erro de importação**: Certifique-se de estar no diretório correto
- **Árvore muito alta**: Use AVL em vez de BST simples
- **Caminho não encontrado**: Verifique se os bairros existem e estão conectados

---

Para mais detalhes, veja `README.md`
