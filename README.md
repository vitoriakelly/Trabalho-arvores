# Trabalho Prático 02 – Árvores Binárias de Busca
https://drive.google.com/drive/folders/110ri-OcG8pR1cwVGolUPuP0N11jMIhhk?usp=sharing

## Disciplina

Algoritmos e Complexidade Computacional

## Integrantes

* Vitoria Kelly Costa Leopoldo

## Estrutura do Projeto

```text
trabalho-arvores/
│
├── graphs/
│
├── results/
│   └── resultados.csv
│
├── src/
│   ├── avl.py
│   ├── benchmark.py
│   ├── bst.py
│   ├── llrb.py
│   ├── main.py
│   └── plots.py
│
└── README.md
```

## Requisitos

* Python 3.10 ou superior
* Matplotlib

## Instalação

Instalar dependências:

```bash
pip3 install matplotlib
```

## Teste das Estruturas

Executar:

```bash
cd src
python3 main.py
```

O programa executará testes básicos das estruturas:

* BST
* AVL
* LLRB

## Execução dos Experimentos

Executar:

```bash
cd src
python3 benchmark.py
```

Ao final da execução será gerado:

```text
results/resultados.csv
```

contendo os resultados experimentais.

## Geração dos Gráficos

Executar:

```bash
cd src
python3 plots.py
```

Os gráficos serão gerados automaticamente na pasta:

```text
graphs/
```

## Métricas Coletadas

O sistema coleta as seguintes métricas:

* Tempo médio de inserção
* Tempo médio de busca
* Tempo médio de remoção
* Altura final da árvore
* Altura máxima observada
* Número de rotações
* Número de trocas de cor (LLRB)

## Cenários Avaliados

* Inserção aleatória
* Inserção ordenada crescente
* Inserção ordenada decrescente

## Tamanhos das Instâncias

Foram utilizados os seguintes tamanhos:

```text 
n = 1.000
n = 5.000
n = 10.000
n = 50.000
n = 100.000
```

## Observações

As árvores AVL e LLRB realizam balanceamento automático, enquanto a BST simples pode degradar para uma estrutura linear quando submetida a inserções ordenadas.


by:Vitoria kelly
