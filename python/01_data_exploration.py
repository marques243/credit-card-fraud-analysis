import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# Indica onde está o ficheiro CSV
PROJECT_ROOT = Path(__file__).resolve().parents[1]
data_path = PROJECT_ROOT / "data" / "raw" / "creditcard.csv"

# Dar load ao dataset
df = pd.read_csv(data_path)

print("\nPRIMEIRAS 5 LINHAS")
print(df.head())

print("\nDIMENSÕES DO DATASET")
print(df.shape)

print("\nINFORMAÇÃO DO DATASET")
df.info()

print("\nESTATÍSTICAS DESCRITIVAS")
print(df.describe())

print("\nVALORES EM FALTA")
print(df.isnull().sum())

print("\nREGISTOS DUPLICADOS")
print(df.duplicated().sum())

# ANALISE DE FRAUDE

total_transacoes = len(df)

transacoes_fraude = (df["Class"] == 1).sum()
transacoes_legitimas = (df["Class"] == 0).sum()

taxa_fraude = (transacoes_fraude / total_transacoes) * 100

print("\nANALISE DE FRAUDE")
print("Total de transacoes:", total_transacoes)
print("Transacoes legitimas:", transacoes_legitimas)
print("Transacoes fraudulentas:", transacoes_fraude)
print("Taxa de fraude:", round(taxa_fraude, 4), "%")

# ANALISE DE DUPLICADOS

duplicados = df.duplicated()

print("\nANALISE DE DUPLICADOS")
print("Total de registos duplicados:", duplicados.sum())

print("\nPRIMEIROS REGISTOS DUPLICADOS")
print(df[duplicados].head())

print("\nTOTAL DE REGISTOS ORIGINAIS:")
print(len(df))

print("\nTOTAL DE REGISTOS SEM DUPLICADOS:")
print(len(df.drop_duplicates()))