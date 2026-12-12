# Projeto_Unidade_2
# Iterated Local Search (ILS) para o TSP

Implementação em Python de uma metaheurística **Iterated Local Search (ILS)** com construção gulosa pelo Vizinho Mais Próximo, busca local **2-opt** e perturbação **Double-Bridge (4-opt)** para resolver instâncias euclidianas (`EUC_2D`) da **TSPLIB** (`berlin52`, `kroA100`, `ch150` e `kroA200`).

**Integrante:** Laura Maria Xavier da Câmara Diniz

## Estrutura do Repositório

```text
.
├── README.md
├── relatorio.md
├── apresentacao.pdf
├── instancias/
│   ├── berlin52.tsp
│   ├── kroA100.tsp
│   ├── ch150.tsp
│   └── kroA200.tsp
└── codigo/
    ├── tsp_utils.py
    ├── metaheuristica.py
    └── main.py

## Dependências

* **Python:** versão 3.10 ou superior (testado em Python 3.14.2).
* **Bibliotecas externas:** nenhuma. O código utiliza apenas módulos da biblioteca padrão do Python (`math`, `os`, `platform`, `random`, `statistics`, `time`).
* **Instâncias de entrada:** os arquivos `berlin52.tsp`, `kroA100.tsp`, `ch150.tsp` e `kroA200.tsp` no formato TSPLIB (`EUC_2D`) devem estar na pasta `instancias/`.

## Comando para Rodar

Abra o terminal na pasta `codigo/` e execute:

```bash
cd codigo
python main.py
```

*(Em ambientes Linux onde `python` não esteja vinculado ao Python 3, utilize `python3 main.py`.)*

## Como Reproduzir os Resultados do Relatório

Para reproduzir exatamente os números da tabela de resultados em `relatorio.md`, não é necessário alterar parâmetros nem passar argumentos na linha de comando:

1. Mantenha os quatro arquivos `.tsp` em `instancias/` e execute `python main.py` a partir de `codigo/`.

2. O arquivo `codigo/main.py` já possui fixadas as 10 sementes (`[42, 101, 202, 303, 404, 505, 606, 707, 808, 909]`), as 10 réplicas por instância e o parâmetro `MAX_ITER_SEM_MELHORA = 250`.

3. Ao final da execução, o script imprime a tabela resumo com `Best (UB)`, `Média`, `Desvio Padrão`, `Tempo Médio (s)`, `Gap Best (%)` e `Gap Médio (%)`, correspondentes aos valores reportados no relatório. Os custos e gaps são reproduzíveis pelas sementes fixas, enquanto os tempos de execução dependem do hardware e da carga da máquina utilizada.