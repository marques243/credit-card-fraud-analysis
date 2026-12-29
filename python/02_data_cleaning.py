import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

# LOAD AO CSV ORIGINAL
data_path = PROJECT_ROOT / "data" / "raw" / "creditcard.csv"
df = pd.read_csv(data_path)

#Verificar os duplicados
duplicados = df.duplicated().sum()

print("Duplicados Encontrados:", duplicados)

df_clean = df.drop_duplicates().copy()

output_path = PROJECT_ROOT / "data" / "cleaned" / "creditcard_cleaned.csv"

df_clean.to_csv(output_path,index=False)

# Verificar resultado
print("\nLIMPEZA CONCLUIDA")
print("Registos originais:", len(df))
print("Registos finais:", len(df_clean))
print("Duplicados restantes:", df_clean.duplicated().sum())
print("Ficheiro guardado em:", output_path)