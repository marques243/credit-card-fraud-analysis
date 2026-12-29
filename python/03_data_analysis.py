import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pathlib import Path


# Localizar o projeto
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Carregar dataset limpo
data_path = PROJECT_ROOT / "data" / "cleaned" / "creditcard_cleaned.csv"
df = pd.read_csv(data_path)

# Separar transações legítimas e fraudulentas
legitimas = df[df["Class"] == 0]
fraudes = df[df["Class"] == 1]

# Análise financeira
print("\nANALISE FINANCEIRA")

print("Valor total das transacoes:",
      round(df["Amount"].sum(), 2))

print("Valor total das transacoes legitimas:",
      round(legitimas["Amount"].sum(), 2))

print("Valor total das transacoes fraudulentas:",
      round(fraudes["Amount"].sum(), 2))

print("Valor medio das transacoes:",
      round(df["Amount"].mean(), 2))

print("Valor medio das fraudes:",
      round(fraudes["Amount"].mean(), 2))

print("Valor medio das transacoes legitimas:",
      round(legitimas["Amount"].mean(), 2))

# INDICADORES DE FRAUDE APOS LIMPEZA

total_fraudes = len(fraudes)
taxa_fraude = (total_fraudes / len(df)) * 100

percentagem_valor_fraude = (
    fraudes["Amount"].sum() / df["Amount"].sum()
) * 100

print("\nINDICADORES DE FRAUDE APOS LIMPEZA")
print("Numero de fraudes:", total_fraudes)
print("Taxa de fraude:", round(taxa_fraude, 4), "%")
print(
    "Percentagem do valor total associada a fraude:",
    round(percentagem_valor_fraude, 4), "%"
)


#FRAUDES POR HORA MÉDIA

df["Hour"] = (df["Time"] //3600).astype(int)

fraudes_por_hora = (
    df[df["Class"] == 1 ]
    .groupby("Hour")
    .size()
)

print("\nFRAUDES POR HORA")
print(fraudes_por_hora)

print("\nHORAS COM MAIS FRAUDE")
print("Hora: ",fraudes_por_hora.idxmax())
print("Número de fraudes:", fraudes_por_hora.max())


#TAXA DE FRAUDES POR HORA

analise_horaria = df.groupby("Hour").aggregate(
    Total_transacoes=("Class","count"),
    Total_fraudes=("Class","sum")
)

analise_horaria["Taxa_Fraude"] = (
    analise_horaria["Total_fraudes"] /
    analise_horaria["Total_transacoes"]
) * 100

print("\n TAXA DE FRAUDE POR HORA")
print(analise_horaria.sort_values("Taxa_Fraude", ascending=False
).head(10))

#GRÁFICO - TAXA DE FRAUDE POR HORA


top_10_horas = analise_horaria.sort_values(
    "Taxa_Fraude", ascending=False
).head(10)

top_10_horas["Taxa_Fraude"].sort_values().plot(
    kind="bar",
    figsize=(10, 6),
    title="Top 10 períodos com maior taxa de fraude"
)

plt.ylabel("Taxa de fraude (%)")
plt.xlabel("Hora relativa")
plt.tight_layout()
#plt.show()


#EXPORTAR GRAFICO

pasta_projeto = Path(__file__).resolve().parent.parent
pasta_cleaned = pasta_projeto / "data" / "cleaned"

analise_horaria.to_csv(
    pasta_cleaned / "analise_horaria.csv",
    index=True
)

# RESUMO FINANCEIRO - KPIs

total_transacoes = len(df)

total_fraudes = df["Class"].sum()

taxa_fraude = (total_fraudes / total_transacoes) * 100

valor_total_transacoes = df["Amount"].sum()

valor_total_fraudes = df[df["Class"] == 1]["Amount"].sum()

valor_medio_transacao = df["Amount"].mean()

valor_medio_fraude = df[df["Class"] == 1]["Amount"].mean()

# CRIAR DATAFRAME DE KPIs

kpis = pd.DataFrame({
    "KPI": [
        "Total de Transacoes",
        "Total de Fraudes",
        "Taxa de Fraude (%)",
        "Valor Total Transacoes",
        "Valor Total Fraudes",
        "Valor Medio Transacao",
        "Valor Medio Fraude"
    ],
    "Valor": [
        total_transacoes,
        total_fraudes,
        taxa_fraude,
        valor_total_transacoes,
        valor_total_fraudes,
        valor_medio_transacao,
        valor_medio_fraude
    ]
})

# EXPORTAR KPIs

kpis.to_csv(
    pasta_cleaned / "kpis_financeiros.csv",
    index=False
)

pd.set_option("display.float_format", "{:,.2f}".format)
print(kpis)

# ANALISE DOS MONTANTES DAS TRANSAÇÕES

montantes_por_tipo = df.groupby("Class")["Amount"].agg(
    ["count", "mean", "median", "sum", "max"]
)

print("\nAnalise dos montantes por tipo de transação:")
print(montantes_por_tipo)

#analise dos percentis dos montantes 

percentis = df.groupby("Class")["Amount"].quantile(
    [0.25, 0.50, 0.75, 0.90, 0.95, 0.99]
)

print("\nAnalise dos percentis dos montates")
print(percentis)

# BOXPLOT DOS MONTANTES POR TIPO DE TRANSAÇÃO

plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="Class", y="Amount", showfliers=False)
plt.ylim(0,500)

plt.title("Distribuição dos montantes por tipo de transação")
plt.xlabel("Tipo de transação (0 = legitima, 1 = fraudulenta)")
plt.ylabel("Montante")
plt.xticks([0, 1], ["Legítimas", "Fraudulentas"])


# ANALISE DAS VARIAVEIS DE V1 A V28

variaveis_pca = [col for col in df.columns if col.startswith("V")]

medias_pca = df.groupby("Class")[variaveis_pca].mean()

print("\nMedia das variaveis V1 a V28 por tipo de transação")
print(medias_pca.T.round(4))

# Diferença entre as médias das classes

diferencas_pca = (
    medias_pca.loc[1] - medias_pca.loc[0]
).to_frame(name="Diferenca_Media")

diferencas_pca["Diferenca_Absoluta"] = (
    diferencas_pca["Diferenca_Media"].abs()
)

diferencas_pca = diferencas_pca.sort_values(
    by="Diferenca_Absoluta",
    ascending=False
)

print("\nVariáveis PCA com maior diferença entre classes:")
print(diferencas_pca.round(4))

# Gráfico das 10 variáveis PCA com maior diferença entre classes

top_10_pca = diferencas_pca.head(10)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=top_10_pca.reset_index(),
    x="Diferenca_Absoluta",
    y="index"
)

plt.title("Top 10 Variáveis PCA com Maior Diferença entre Classes")
plt.xlabel("Diferença Absoluta entre Médias")
plt.ylabel("Variável PCA")

# Distribuição da variável V14 por classe

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Class",
    y="V14",
    showfliers=False
)

plt.title("Distribuição da variável V14 por tipo de transação")
plt.xlabel("Tipo de Transação")
plt.ylabel("Valor de V14")

plt.xticks([0, 1], ["Legítimas", "Fraudulentas"])



# Estatísticas da variável V14 por classe

estatisticas_v14 = df.groupby("Class")["V14"].describe()

print("\nEstatísticas da variável V14:")
print(estatisticas_v14.round(4))


# Distribuição da variável V3 por classe

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Class",
    y="V3",
    showfliers=False
)

plt.title("Distribuição da variável V3 por tipo de transação")
plt.xlabel("Tipo de Transação")
plt.ylabel("Valor de V3")

plt.xticks([0, 1], ["Legítimas", "Fraudulentas"])

#ESTATISTICAS DA V3

estatisticas_v3 = df.groupby("Class")["V3"].describe()

print("\nEstatísticas da variável V3:")
print(estatisticas_v3.round(4))


# Distribuição da variável V17 por classe

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Class",
    y="V17",
    showfliers=False
)

plt.title("Distribuição da variável V17 por tipo de transação")
plt.xlabel("Tipo de Transação")
plt.ylabel("Valor de V17")

plt.xticks([0, 1], ["Legítimas", "Fraudulentas"])

#Estatistica da V17

estatisticas_v17 = df.groupby("Class")["V17"].describe()

print("\nEstatísticas da variável V17:")
print(estatisticas_v17.round(4))

#Distribuição variavel V12
plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Class",
    y="V12",
    showfliers=False
)

plt.title("Distribuição da variável V12 por tipo de transação")
plt.xlabel("Tipo de Transação")
plt.ylabel("Valor de V12")

plt.xticks([0, 1], ["Legítimas", "Fraudulentas"])

#Estatistica da V12

estatisticas_v12 = df.groupby("Class")["V12"].describe()

print("\nEstatísticas da variável V12:")
print(estatisticas_v12.round(4))


#Matriz de correlação

matriz_correlacao = df.corr()

print("\nMatriz de correlação:")
print(matriz_correlacao.round(2))

# Heatmap das correlações com a variável Class

correlacoes_class = matriz_correlacao[["Class"]].sort_values(
    by="Class"
)

plt.figure(figsize=(6, 10))

sns.heatmap(
    correlacoes_class,
    annot=True,
    cmap="coolwarm",
    center=0,
    fmt=".2f"
)

plt.title("Correlação das variáveis com Class")
plt.show()