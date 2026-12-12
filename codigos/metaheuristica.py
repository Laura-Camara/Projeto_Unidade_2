import random
from typing import List, Tuple
from tsp_utils import calcular_custo_rota


def gerar_solucao_inicial_gulosa(matriz_dist: List[List[int]], rng: random.Random) -> List[int]:
    """
    Gera uma rota inicial (permutação de 0 a n-1) usando a heurística gulosa
    do Vizinho Mais Próximo (Nearest Neighbor).

    A cidade inicial é sorteada com o gerador `rng` (controlado pela semente
    da réplica) para que diferentes execuções partam de pontos distintos,
    mantendo 100% de reprodutibilidade.
    """
    n = len(matriz_dist)
    cidade_inicial = rng.randint(0, n - 1)
    nao_visitadas = set(range(n))
    nao_visitadas.remove(cidade_inicial)

    rota = [cidade_inicial]
    atual = cidade_inicial

    # A cada passo, escolhe a cidade não visitada mais próxima da cidade atual
    while nao_visitadas:
        proxima = min(nao_visitadas, key=lambda cidade: matriz_dist[atual][cidade])
        rota.append(proxima)
        nao_visitadas.remove(proxima)
        atual = proxima

    return rota


def busca_local_2opt(rota: List[int], matriz_dist: List[List[int]]) -> Tuple[List[int], int]:
    """
    Refina uma rota usando busca local 2-opt com estratégia First Improvement
    (aplica a primeira troca de duas arestas que reduza o custo total).

    Ao inverter o segmento entre os índices `i + 1` e `j`, substituímos as
    arestas (a, b) e (c, d) pelas arestas (a, c) e (b, d), eliminando
    cruzamentos típicos em rotas euclidianas. Repete até não haver melhoria.
    """
    n = len(rota)
    melhor_rota = rota[:]
    melhorou = True

    while melhorou:
        melhorou = False
        for i in range(n - 1):
            for j in range(i + 2, n):
                # Em um ciclo fechado, i=0 e j=n-1 compartilham a mesma aresta
                # de fechamento entre o último e o primeiro nó; ignora esse par.
                if i == 0 and j == n - 1:
                    continue

                a, b = melhor_rota[i], melhor_rota[i + 1]
                c, d = melhor_rota[j], melhor_rota[(j + 1) % n]

                custo_atual = matriz_dist[a][b] + matriz_dist[c][d]
                custo_novo = matriz_dist[a][c] + matriz_dist[b][d]

                if custo_novo < custo_atual:
                    # Inverte a subrota entre i+1 e j (inclusive) para reconectar sem b -> c direto
                    melhor_rota[i + 1 : j + 1] = reversed(melhor_rota[i + 1 : j + 1])
                    melhorou = True
                    break
            if melhorou:
                break

    custo_final = calcular_custo_rota(melhor_rota, matriz_dist)
    return melhor_rota, custo_final


def perturbacao_double_bridge(rota: List[int], rng: random.Random) -> List[int]:
    """
    Aplica a perturbação Double-Bridge (movimento 4-opt clássico para TSP).

    Divide a rota em 4 segmentos contíguos A, B, C e D e os reagrupa na ordem
    [A, D, C, B]. Como esse movimento altera 4 arestas simultaneamente, ele
    costuma ser forte o suficiente para tirar o 2-opt de um ótimo local sem
    destruir completamente a estrutura boa da rota.
    """
    n = len(rota)
    if n < 8:
        # Para rotas muito pequenas, faz uma troca simples de duas posições
        copia = rota[:]
        i, j = sorted(rng.sample(range(n), 2))
        copia[i], copia[j] = copia[j], copia[i]
        return copia

    # Sorteia 3 cortes distintos em 1..n-1 para formar 4 partes não vazias
    p1, p2, p3 = sorted(rng.sample(range(1, n), 3))

    parte_a = rota[:p1]
    parte_b = rota[p1:p2]
    parte_c = rota[p2:p3]
    parte_d = rota[p3:]

    return parte_a + parte_d + parte_c + parte_b


def executar_ils(
    matriz_dist: List[List[int]],
    seed: int,
    max_iter_sem_melhora: int = 250
) -> Tuple[List[int], int, int]:
    """
    Executa Iterated Local Search (ILS):
      1. Gera solução inicial gulosa e aplica 2-opt até ótimo local.
      2. Em cada iteração, perturba a solução corrente via Double-Bridge,
         aplica 2-opt na rota perturbada e avalia aceitação.

    Critério de parada: encerra quando `iter_sem_melhora` atinge
    `max_iter_sem_melhora` (nenhuma nova melhor solução global encontrada).

    Retorna: (melhor_rota, melhor_custo, total_iteracoes)
    """
    rng = random.Random(seed)

    # Solução inicial e primeiro ótimo local
    solucao_inicial = gerar_solucao_inicial_gulosa(matriz_dist, rng)
    melhor_rota, melhor_custo = busca_local_2opt(solucao_inicial, matriz_dist)

    rota_atual = melhor_rota[:]
    custo_atual = melhor_custo

    iter_sem_melhora = 0
    total_iteracoes = 0

    while iter_sem_melhora < max_iter_sem_melhora:
        total_iteracoes += 1

        # Perturbação para escapar do ótimo local atual
        rota_perturbada = perturbacao_double_bridge(rota_atual, rng)

        # Intensificação com busca local 2-opt
        rota_candidata, custo_candidato = busca_local_2opt(rota_perturbada, matriz_dist)

        # Aceita solução candidata apenas se melhorar estritamente a solução corrente
        if custo_candidato < custo_atual:
            rota_atual = rota_candidata
            custo_atual = custo_candidato

            # Atualiza o recorde global e zera o contador de estagnação
            if custo_candidato < melhor_custo:
                melhor_rota = rota_candidata[:]
                melhor_custo = custo_candidato
                iter_sem_melhora = 0
            else:
                iter_sem_melhora += 1
        else:
            iter_sem_melhora += 1

    return melhor_rota, melhor_custo, total_iteracoes