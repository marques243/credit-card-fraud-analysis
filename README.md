# Análise de Fraude em Cartões de Crédito e Análise Financeira

## Sobre o Projeto

Este projeto tem como objetivo analisar transações de cartões de crédito e identificar padrões associados a possíveis fraudes.

Ao longo do projeto, utilizei Python para explorar, limpar e analisar os dados, apliquei modelos de Machine Learning para comparar os seus resultados e desenvolvi um dashboard no Tableau para apresentar os principais indicadores e conclusões.

Este projeto permitiu-me desenvolver competências práticas em Análise de Dados, análise financeira, visualização de dados e interpretação de resultados.

## Objetivos do Projeto

- Analisar transações legítimas e fraudulentas.
- Identificar padrões associados a transações fraudulentas.
- Avaliar o montante financeiro associado às fraudes.
- Analisar a distribuição das fraudes ao longo do período da amostra.
- Comparar os resultados de diferentes modelos de classificação.
- Criar um dashboard para apresentar os resultados principais encontrados.

## Dataset

**Fonte:** Kaggle — Credit Card Fraud Detection

[https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

O conjunto de dados original contém 284.807 transações e 31 colunas.

Principais variáveis:

- `Time`: Segundos decorridos desde o início do período de observação.
- `V1` a `V28`: Variáveis anonimizadas obtidas através da técnica de análise chamada Análise de Componentes Principais (PCA).
- `Amount`: Valor monetário da transação.
- `Class`: Indica se a transação é legítima (0) ou fraudulenta (1).

## Limpeza e Preparação dos Dados

Durante a fase de preparação dos dados, realizei a identificação e remoção de duplicados exatos.

| Indicador               |   Valor |
| ----------------------- | ------: |
| Transações originais    | 284.807 |
| Transações após limpeza | 283.726 |
| Transações fraudulentas |     473 |
| Transações legítimas    | 283.253 |

Na exploração inicial, não foram identificados valores em falta.

## Análise Exploratória de Dados

As análises incluíram:

- Distribuição das transações legítimas e fraudulentas.
- Taxa de fraude.
- Análise dos montantes das transações.
- Análise temporal das fraudes.
- Comparação das variáveis anonimizadas entre as duas classes.
- Análise de correlação entre as variáveis.

### Principais Conclusões

- As transações fraudulentas representam aproximadamente 0,1667% das transações após a limpeza dos dados.
- As transações fraudulentas apresentam um valor médio superior ao das transações legítimas, mas uma mediana inferior.
- A hora relativa 26 apresentou a maior taxa de fraude observada, aproximadamente 1,56%.
- A hora relativa 11 apresentou o maior número absoluto de fraudes, com 43 ocorrências.
- Algumas variáveis anonimizadas, como V14, V17 e V12, apresentaram correlações relevantes com a variável que identifica as fraudes.

As horas analisadas são relativas ao período de observação do dataset e não correspondem diretamente às horas reais do relógio.

## Machine Learning

Nesta fase, explorei dois modelos de classificação:

- Regressão Logística (Logistic Regression)
- Random Forest

O conjunto de dados foi dividido em 80% para treino e 20% para teste, mantendo a proporção entre transações legítimas e fraudulentas.

### Comparação dos Modelos

Os resultados abaixo correspondem ao threshold de 0,2.

| Modelo              | Precision | Recall | F1-score |
| ------------------- | --------: | -----: | -------: |
| Regressão Logística |      0,83 |   0,68 |     0,75 |
| Random Forest       |      0,87 |   0,81 |     0,84 |

O Random Forest apresentou melhores resultados nas métricas analisadas, entre os modelos e configurações testados.

A alteração do threshold permitiu aumentar a quantidade de fraudes detetadas, embora também tenha aumentado o número de transações legítimas sinalizadas incorretamente.

Esta componente permitiu-me desenvolver conhecimentos iniciais sobre classificação, avaliação de modelos e análise de resultados de Machine Learning.

## Dashboard em Tableau

Desenvolvi um dashboard no Tableau para apresentar os principais indicadores financeiros e resultados da análise.

O dashboard inclui:

- Montante total das transações.
- Número total de transações.
- Montante associado às transações fraudulentas.
- Número total de fraudes.
- Taxa de fraude.
- Taxa de fraude por hora da amostra.
- Comparação do desempenho dos modelos de classificação.

O objetivo do dashboard é apresentar os resultados de forma visual, clara e acessível.

## Ferramentas Utilizadas

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Tableau
- Excel

## Estrutura do Projeto

```text
credit-card-fraud-analysis/
├── data/
│   ├── raw/
│   └── cleaned/
├── python/
│   ├── 01_data_exploration.py
│   ├── 02_data_cleaning.py
│   ├── 03_data_analysis.py
│   └── 04_machine_learning.py
├── sql/
├── tableau/
├── documentation/
└── README.md
```

## Limitações do Projeto

- O dataset não contém informação sobre o tipo de transação, como pagamentos online, levantamentos em ATM ou pagamentos contactless.
- As variáveis V1 a V28 são anonimizadas e não podem ser interpretadas diretamente como características de negócio.
- O período de observação dos dados é limitado.
- O montante associado às fraudes não representa necessariamente perdas financeiras efetivas.
- Os resultados dos modelos dependem das configurações utilizadas e do threshold escolhido.

## Conclusão

Este projeto permitiu-me aplicar conhecimentos de Análise de Dados a um problema realista da área financeira.

Através da utilização de Python, Tableau e técnicas iniciais de Machine Learning, consegui explorar os dados, identificar padrões, analisar indicadores financeiros e apresentar os resultados de forma visual.

Foi uma experiência importante para desenvolver as minhas competências práticas em Data Analytics e construir o meu portefólio profissional.
