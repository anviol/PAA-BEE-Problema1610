# Verificação de Loops em Dependências de Documentos

## Problema
Dudu precisa de um conjunto de documentos. Cada documento pode depender de outros documentos, formando um grafo **direcionado** de dependências. Se existir um **loop** (ciclo), Dudu nunca termina.

**Entrada**
- A primeira linha: inteiro `T` (número de casos).
- Para cada caso:
  - Linha com `N` (número de documentos) e `M` (número de dependências).
  - `M` linhas com `A B` significando **A depende de B** (aresta `A → B`). Pode haver dependências repetidas.

**Saída**
- Para cada caso, imprimir:
  - `SIM` se existir pelo menos um loop (ciclo),
  - `NAO` caso contrário.

## Solução (Topological Sort de Kahn)
Utilizamos o algoritmo de Kahn para ordenação topológica:
1. Calculamos o **grau de entrada** de cada nó (quantas dependências ele tem).
2. Iniciamos uma fila com todos os nós de **grau de entrada 0**.
3. Removemos nós da fila, “cortando” suas arestas e reduzindo o grau de entrada dos vizinhos.
4. Se ao final **não processarmos todos os `N` nós**, existe ao menos um ciclo.

### Por que funciona?
Se há ciclo, nenhum nó do ciclo atinge grau de entrada 0 durante o processo, logo **sobram nós não processados**.

### Complexidade
- **Tempo:** `O(N + M)`
- **Memória:** `O(N + M)`

Funciona bem para os limites do problema (até `N = 10^4`, `M = 3*10^4`).

## Como executar

### Pré-requisitos
- Python **3.9** (ou superior compatível).

### Rodando com arquivo de entrada
No terminal, dentro da pasta do projeto:

```bash
python3 main.py < entrada_teste.txt