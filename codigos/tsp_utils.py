import math
from typing import List, Tuple

def carregar_instancia_tsp(caminho_arquivo: str) -> List[Tuple[float, float]]:
    """
    Lê um arquivo no formato TSPLIB (EDGE_WEIGHT_TYPE: EUC_2D)
    e retorna uma lista de coordenadas (x, y) indexadas de 0 a n-1.
    """
    coordenadas = []
    lendo_coordenadas = False

    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if not linha:
                continue
            if linha == "NODE_COORD_SECTION":
                lendo_coordenadas = True
                continue
            if linha == "EOF":
                break
            if lendo_coordenadas:
                partes = linha.split()
                # partes[0] é o ID da cidade (1-based), partes[1] é X, partes[2] é Y
                x = float(partes[1])
                y = float(partes[2])
                coordenadas.append((x, y))

    return coordenadas

def distancia_euc_2d(c1: Tuple[float, float], c2: Tuple[float, float]) -> int:
    """
    Calcula a distância euclidiana arredondada para o inteiro mais próximo,
    conforme padrão oficial da TSPLIB (nint).
    """
    dx = c1[0] - c2[0]
    dy = c1[1] - c2[1]
    return int(math.sqrt(dx * dx + dy * dy) + 0.5)

def construir_matriz_distancias(coordenadas: List[Tuple[float, float]]) -> List[List[int]]:
    """
    Pré-calcula a matriz de distâncias NxN para acelerar a avaliação da busca local.
    """
    n = len(coordenadas)
    matriz = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dist = distancia_euc_2d(coordenadas[i], coordenadas[j])
            matriz[i][j] = dist
            matriz[j][i] = dist
    return matriz

def calcular_custo_rota(rota: List[int], matriz_dist: List[List[int]]) -> int:
    """
    Calcula o custo total de um ciclo hamiltoniano (rota fechada).
    """
    custo = 0
    n = len(rota)
    for i in range(n):
        origem = rota[i]
        destino = rota[(i + 1) % n]
        custo += matriz_dist[origem][destino]
    return custo