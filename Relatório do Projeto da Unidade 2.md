# UNIVERSIDADE FEDERAL DO RIO GRANDE DO NORTE (UFRN)

# ESCOLA DE CIÊNCIAS E TECNOLOGIA (ECT)

INTRODUÇÃO À OTIMIZAÇÃO

# LAURA MARIA XAVIER DA CÂMARA DINIZ

# PROJETO DA UNIDADE 2

### NATAL/RN

### DEZEMBRO/2026

## **SUMÁRIO**

[**1 INTRODUÇÃO	4**](#1-introdução)

[**2 METODOLOGIA E ALGORITMO PROPOSTO	5**](#2-metodologia-e-algoritmo-proposto)

[**3 PROTOCOLO EXPERIMENTAL E AMBIENTE COMPUTACIONAL	7**](#3-protocolo-experimental-e-ambiente-computacional)

[**4 RESULTADOS E ANÁLISES	8**](#4-resultados-e-análises)

[**5 CONCLUSÃO	10**](#5-conclusão)

[**REFERÊNCIAS	11**](#referências)

# **1 INTRODUÇÃO** {#1-introdução}

O Problema do Caixeiro Viajante (TSP, *Travelling Salesman Problem*) é um dos problemas clássicos de otimização combinatória, caracterizado pela busca de um ciclo hamiltoniano fechado de custo mínimo que visite cada cidade de um conjunto exatamente uma vez e retorne ao ponto de partida. Em sua formulação simétrica com métrica euclidiana bidimensional (EUC\_2D), conforme o padrão da TSPLIB, a distância entre duas cidades de coordenadas $({x}_{i}\ ,\ {y}_{i})$ e $({x}_{j}\ ,{y}_{j}\ )$ é calculada como a distância euclidiana arredondada para o inteiro mais próximo, dada por ${d}_{ij}=⌊\sqrt{{({x}_{i}-{x}_{j})}^{2}+{({y}_{i}-{y}_{j})}^{2}}+0.5⌋{\ }$. Apesar da simplicidade de seu enunciado, o crescimento fatorial do espaço de soluções torna a resolução exata inviável para instâncias de porte médio e grande em tempo hábil, motivando o emprego de metaheurísticas capazes de obter soluções de alta qualidade com esforço computacional controlado.

Neste trabalho, investiga-se o desempenho de uma metaheurística Iterated Local Search (ILS) combinada à busca local *2-opt* e à perturbação *Double-Bridge* (4-opt) sobre quatro instâncias consagradas da TSPLIB: *berlin52* ($n=52$, ótimo conhecido $7542$), *kroA100* ($n=100$, ótimo conhecido $21282$), *ch150* ($n=150$, ótimo conhecido $6528$) e *kroA200* ($n=200$, ótimo conhecido $29368$). O objetivo é avaliar a proximidade em relação aos valores ótimos conhecidos, a estabilidade estocástica entre múltiplas execuções independentes e a escalabilidade do tempo computacional em uma implementação desenvolvida em Python.

# **2 METODOLOGIA E ALGORITMO PROPOSTO** {#2-metodologia-e-algoritmo-proposto}

A solução candidata é representada como uma permutação de tamanho *n* dos índices das cidades, de *0* a *n \- 1*, interpretada como um ciclo fechado no qual a última cidade da sequência se conecta diretamente à primeira. O custo total de uma rota é obtido somando-se as distâncias entre cidades consecutivas no ciclo a partir de uma matriz de distâncias pré-computada de dimensão $n\times n$, o que reduz o custo de consulta de pares de cidades durante as buscas e avaliações.

A construção da solução inicial segue a heurística gulosa do Vizinho Mais Próximo (*Nearest Neighbor*). A partir de uma cidade inicial sorteada pelo gerador pseudo aleatório associado à semente da execução, o algoritmo incorpora sucessivamente a cidade ainda não visitada mais próxima da cidade corrente até completar a permutação. Essa estratégia produz rotas iniciais razoavelmente estruturadas em tempo curto, ao mesmo tempo em que a escolha aleatória da cidade de origem introduz variabilidade inicial controlada entre réplicas.

Para intensificação, emprega-se a busca local *2-opt* sob estratégia *First Improvement*. O procedimento examina pares de arestas não adjacentes $(a,\ b)$ e $(c,\ d)$ do ciclo e verifica se a substituição por $(a,\ c)$ e $(b,\ d)$, realizada por meio da inversão do segmento intermediário da rota, reduz o custo total. Sempre que uma melhoria é encontrada, a alteração é aplicada e a varredura prossegue até que nenhuma troca *2-opt* diminua o custo, caracterizando um ótimo local para essa vizinhança.

Como a busca local *2-opt* tende a ficar retida em ótimos locais, aplica-se a perturbação *Double-Bridge* (movimento 4-opt não sequencial) nas iterações do ILS. A rota corrente é particionada em quatro segmentos contíguos \[A, B, C, D\] por meio de três pontos de corte sorteados e ordenados, sendo reagrupada na sequência \[A, D, C, B\]. Esse rearranjo rompe quatro arestas de maneira não contígua, dificultando que uma única passagem do *2-opt* desfaça a perturbação e favorecendo a exploração de outras regiões do espaço de busca.

O critério de aceitação adotado aceita uma rota candidata refinada pelo *2-opt* apenas quando seu custo é estritamente menor que o custo da solução corrente$(cust{o}_{-}candidato\ <\ cust{o}_{-}atual)$. Quando a candidata supera também o melhor custo global registrado até então, o recorde é atualizado e o contador de estagnação é zerado; caso contrário, o contador é incrementado. A execução encerra quando o número de iterações consecutivas sem melhora do melhor global atinge o limite fixo $ma{x}_{-}ite{r}_{-}se{m}_{-}melhora\ =250$. Essa regra foi escolhida por permitir que execuções produtivas continuem explorando enquanto geram ganhos, interrompendo de forma determinística e reproduzível quando o processo estagna.

# **3 PROTOCOLO EXPERIMENTAL E AMBIENTE COMPUTACIONAL** {#3-protocolo-experimental-e-ambiente-computacional}

Para contemplar a natureza estocástica da metaheurística, cada uma das quatro instâncias foi executada de forma independente por 10 réplicas, utilizando o conjunto fixo de sementes \[42, 101, 202, 303, 404, 505, 606, 707, 808, 909\]. Cada réplica instanciou seu próprio gerador pseudo aleatório com a respectiva semente, assegurando reprodutibilidade integral dos experimentos. O único parâmetro ajustável do método, MAX\_ITER\_SEM\_MELHORA \= 250, foi definido previamente e mantido constante em todas as instâncias e execuções, sem calibração posterior orientada pelos resultados obtidos em instâncias específicas.

A qualidade das soluções foi mensurada pelo percentual de gap em relação ao valor ótimo conhecido de referência, calculado como $Gap\ (%)=\frac{UB\ -\ Referência}{Referência}\times 100$, onde $UB$ representa o limite superior obtido pela rota encontrada. Além do melhor valor encontrado $(Best)$, registraram-se a média, o desvio padrão e o tempo médio de execução em segundos por réplica.

Os experimentos foram realizados em ambiente GitHub Codespaces sobre o sistema operacional Linux 6.8.0-1070-azure, em processador AMD EPYC 7763 64-Core Processor (vCPU alocado ao contêiner), com 7.8 GiB de memória RAM total e interpretador Python 3.14.2, sem uso de bibliotecas externas além da biblioteca padrão.

# **4 RESULTADOS E ANÁLISES** {#4-resultados-e-análises}

A tabela 1 consolida os resultados agregados das dez réplicas para cada instância avaliada, comparando os valores obtidos aos respectivos ótimos conhecidos da TSPLIB.

**Tabela 1** – Resultados das dez réplicas para cada instância avaliada

| Instância | n | Ótimo | Best (UB) | Média | Desvio Padrão | Tempo Médio (s)  | Gap Best (%)  | Gap Médio (%) |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| berlin52 | 52  | 7542 | 7542 | 7565.30 | 73.68 | 690 | 0.00% | 0.31%  |
| kroA100 | 100  | 21282 | 21282 | 21288.10 | 19.29 | 5.049 | 0.00% | 0.03%  |
| ch150 | 150  | 6528 | 6528 | 6562.90 | 21.51 | 14.689 | 0.00% | 0.53%  |
| kroA200 | 200  | 29368 | 29383 | 29494.10 | 83.39 | 50.199  | 0.00% | 0.43%  |

**Fonte:** Autoria própria.

Os resultados evidenciam elevada capacidade de intensificação e diversificação do ILS com *2-opt* e *Double-Bridge* nas instâncias testadas. O algoritmo alcançou o ótimo global conhecido (0.00% de gap no Best) em três das quatro instâncias: *berlin52, kroA100* e *ch150*. Na instância de maior porte, *kroA200*, o melhor custo obtido foi 29383, situando-se apenas 15 unidades acima do ótimo 29368, o que corresponde a um gap best de 0.05% e um gap médio de 0.43% ao longo das dez execuções.

A análise réplica a réplica destaca a relevância de executar múltiplas sementes em vez de depender de uma única simulação. Em *berlin52*, nove das dez sementes atingiram exatamente 7542, mas a execução com semente 303 permaneceu em uma solução de custo 7775 (gap de 3.09%), elevando a média para 7565.30 e o desvio padrão para 73.68. Em *kroA100*, nove réplicas também convergiram ao ótimo 21282 e apenas a semente 303 encerrou em 21343 (gap de 0.29%), resultando no menor gap médio do experimento (0.03%). Já em *ch150*, todas as nove primeiras sementes encerraram com gaps entre 0.32% e 1.12%, cabendo à décima réplica (semente 909, após 685 iterações) alcançar o ótimo 6528\.

Comparando o comportamento entre as instâncias, observa-se um crescimento acentuado do tempo médio por réplica à medida que $n$ aumenta, passando de 0.690s em *berlin52* para 5.049s em *kroA100*, 14.689s em *ch150* e 50.199s em *kroA200*. Esse aumento decorre tanto da complexidade quadrática por varredura da busca local *2-opt* quanto do maior número de iterações acumuladas antes de atingir o limite de 250 iterações sem melhora global. Em *kroA200*, por exemplo, a semente 606 executou 1207 iterações em 111.044s para obter o melhor custo 29383, enquanto a semente 909 estagnou mais cedo em 317 iterações (18.548s), finalizando com custo 29668 (gap de 1.02%).

Entre as limitações identificadas, destaca-se o custo computacional da implementação em Python puro nas instâncias de 150 e 200 cidades quando o critério de parada permite cadeias extensas de perturbações e buscas locais, bem como a possibilidade de estagnação em certas trajetórias quando o critério de aceitação restringe-se estritamente a melhorias em relação à solução corrente.

# **5 CONCLUSÃO** {#5-conclusão}

A metaheurística *Iterated Local Search* baseada em construção gulosa por vizinho mais próximo, busca local *2-opt* e perturbação *Double-Bridge* mostrou-se eficaz e consistente para as quatro instâncias da TSPLIB avaliadas, alcançando o ótimo conhecido em *berlin52*, *kroA100* e *ch150* e obtendo gap de 0.05% no melhor caso em *kroA200* sob um único parâmetro fixo. O protocolo com dez sementes evidenciou tanto a robustez geral do método quanto a variabilidade inerente aos processos estocásticos, reforçando a necessidade de avaliação repetida e registro detalhado do ambiente computacional. Como trabalhos futuros, pode-se investigar critérios de aceitação alternativos (como aceitação com limiar ou *Simulated Annealing* no nível do ILS), estruturas de dados e listas de candidatos para acelerar o *2-opt* em instâncias maiores e comparações com outras metaheurísticas sobre o mesmo protocolo.

## **REFERÊNCIAS** {#referências}

LOURENÇO, H. R.; MARTIN, O. C.; STÜTZLE, T. **Iterated local search**. In: GLOVER, F.; KOCHENBERGER, G. (ed.). Handbook of Metaheuristics. Boston: Kluwer Academic Publishers, 2003\.  

MARTIN, O.; OTTO, S. W.; FELTEN, E. W. **Large-step Markov chains for the traveling salesman problem**. Complex Systems, v. 5, n. 3, 1991\.   

REINELT, G. TSPLIB — **a traveling salesman problem library**. ORSA Journal on Computing, v. 3, n. 4, 1991\. 

