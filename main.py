# main.py
# Python 3.9
#
# Detecta ciclos (loops) em grafos direcionados via algoritmo de Kahn (topological sort).
# Saída: "SIM" se houver pelo menos um ciclo; "NAO" caso contrário, por caso de teste.

import sys
from collections import deque

def tem_ciclo_kahn(n, edges):
    """
    n: número de documentos (1..n)
    edges: lista de arestas (a -> b), significando: documento A depende de B
    Retorna True se existir ciclo, False caso contrário.
    """
    # Lista de adjacência (1-indexada)
    adj = [[] for _ in range(n + 1)]
    # Grau de entrada
    indeg = [0] * (n + 1)

    # Constrói o grafo; dependências repetidas são consideradas (arestas paralelas)
    for a, b in edges:
        adj[a].append(b)
        indeg[b] += 1

    # Fila com todos os nós que não dependem de ninguém no momento
    q = deque(i for i in range(1, n + 1) if indeg[i] == 0)

    processados = 0
    while q:
        u = q.popleft()
        processados += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    # Se não processamos todos os nós, há ciclo
    return processados != n


def ler_ints(stream_tokens, idx):
    """Lê dois inteiros (N, M) a partir de lista de tokens."""
    n = int(stream_tokens[idx]); m = int(stream_tokens[idx + 1])
    return n, m, idx + 2


def main():
    # Lê todo input como tokens, ignorando quebras de linha e espaços extras
    tokens = sys.stdin.read().split()
    if not tokens:
        return
    t = int(tokens[0])
    idx = 1

    out_lines = []
    for _ in range(t):
        # Lê N e M
        n, m, idx = ler_ints(tokens, idx)

        edges = []
        # Lê M pares (A, B)
        for _ in range(m):
            a = int(tokens[idx]); b = int(tokens[idx + 1])
            idx += 2
            # Regra do problema: A depende de B (aresta A -> B), A != B
            edges.append((a, b))

        # Verifica ciclo
        ciclo = tem_ciclo_kahn(n, edges)
        out_lines.append("SIM" if ciclo else "NAO")

    sys.stdout.write("\n".join(out_lines) + ("\n" if out_lines else ""))


if __name__ == "__main__":
    main()