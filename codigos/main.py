import os
import platform
import statistics
import time
from tsp_utils import carregar_instancia_tsp, construir_matriz_distancias
from metaheuristica import executar_ils

# Configuração fixa do protocolo experimental
INSTANCIAS = [
    {"nome": "berlin52", "arquivo": "../instancias/berlin52.tsp", "otimo": 7542},
    {"nome": "kroA100",  "arquivo": "../instancias/kroA100.tsp",  "otimo": 21282},
    {"nome": "ch150",    "arquivo": "../instancias/ch150.tsp",    "otimo": 6528},
    {"nome": "kroA200",  "arquivo": "../instancias/kroA200.tsp",  "otimo": 29368},
]

# 10 sementes fixadas para reprodutibilidade
SEEDS = [42, 101, 202, 303, 404, 505, 606, 707, 808, 909]

# Parâmetro fixo da metaheurística (não alterar entre instâncias)
MAX_ITER_SEM_MELHORA = 250


def calcular_gap(ub: float, otimo: int) -> float:
    """Calcula o percentual de gap em relação ao valor ótimo conhecido."""
    return ((ub - otimo) / otimo) * 100.0


def rodar_experimentos() -> None:
    """Executa o protocolo experimental completo e imprime a tabela em Markdown."""
    base_dir = os.path.dirname(os.path.abspath(__file__))

    print("=" * 80)
    print("EXECUTANDO PROTOCOLO EXPERIMENTAL - ILS (2-opt + Double-Bridge)")
    print(f"Ambiente: {platform.system()} {platform.release()} | Python {platform.python_version()}")
    print(f"Réplicas por instância: {len(SEEDS)} | Parâmetro max_iter_sem_melhora: {MAX_ITER_SEM_MELHORA}")
    print("=" * 80)

    resultados_tabela = []

    for inst in INSTANCIAS:
        caminho = os.path.join(base_dir, inst["arquivo"])
        if not os.path.exists(caminho):
            print(f"[ERRO] Arquivo não encontrado: {caminho}")
            continue

        coordenadas = carregar_instancia_tsp(caminho)
        matriz_dist = construir_matriz_distancias(coordenadas)
        otimo = inst["otimo"]

        custos_finais = []
        tempos_execucao = []

        print(f"\nInstância: {inst['nome']} (n={len(coordenadas)}, Ótimo={otimo})")

        for idx, seed in enumerate(SEEDS, start=1):
            inicio = time.perf_counter()
            _, melhor_custo, iteracoes = executar_ils(
                matriz_dist=matriz_dist,
                seed=seed,
                max_iter_sem_melhora=MAX_ITER_SEM_MELHORA,
            )
            fim = time.perf_counter()

            tempo_seg = fim - inicio
            custos_finais.append(melhor_custo)
            tempos_execucao.append(tempo_seg)
            gap_run = calcular_gap(melhor_custo, otimo)

            print(
                f"  Run {idx:02d} (seed={seed:3d}) -> Custo: {melhor_custo:6d} "
                f"| Gap: {gap_run:5.2f}% | Tempo: {tempo_seg:6.3f}s | Iter: {iteracoes}"
            )

        best_ub = min(custos_finais)
        media_ub = statistics.mean(custos_finais)
        desvio_padrao = statistics.stdev(custos_finais)
        tempo_medio = statistics.mean(tempos_execucao)
        gap_best = calcular_gap(best_ub, otimo)
        gap_medio = calcular_gap(media_ub, otimo)

        resultados_tabela.append({
            "instancia": inst["nome"],
            "n": len(coordenadas),
            "otimo": otimo,
            "best": best_ub,
            "media": media_ub,
            "dp": desvio_padrao,
            "tempo": tempo_medio,
            "gap_best": gap_best,
            "gap_medio": gap_medio,
        })

    print("\n" + "=" * 80)
    print("TABELA RESUMO (FORMATO MARKDOWN PARA O RELATÓRIO)")
    print("=" * 80)
    print("| Instância | n | Ótimo | Best (UB) | Média | Desvio Padrão | Tempo Médio (s) | Gap Best (%) | Gap Médio (%) |")
    print("| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |")
    for r in resultados_tabela:
        print(
            f"| {r['instancia']} | {r['n']} | {r['otimo']} | {r['best']} | "
            f"{r['media']:.2f} | {r['dp']:.2f} | {r['tempo']:.3f} | "
            f"{r['gap_best']:.2f}% | {r['gap_medio']:.2f}% |"
        )


if __name__ == "__main__":
    rodar_experimentos()