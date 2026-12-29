from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.ensemble import RandomForestClassifier

pasta_projeto = Path(__file__).resolve().parent.parent


caminho_dados = pasta_projeto / "data" / "cleaned" / "creditcard_cleaned.csv"

df=pd.read_csv(caminho_dados)

print("Dimensao do dataset: ", df.shape)

print("Primeiras 5 linhas:")
print(df.head())

X = df.drop("Class", axis=1)
Y = df["Class"]

print("\nDimensão de X:", X.shape)
print("\nDimensão de Y:", Y.shape)


X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.2,
    random_state=42,
    stratify=Y
)


print("\nDimensão dos dados de treino: ", X_train.shape)
print("\nDimensão dos dados de teste: ", X_test.shape)

#Verificar a distribuição das classes

print("\nFraudes e transações legítimas nos dados de treino:")
print(Y_train.value_counts())


print("\nFradues e transações legítimas nos dados de teste:")
print(Y_test.value_counts())


#Criar modelo de regressão logistica

modelo = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

#Treinar o modelo

modelo.fit(X_train, Y_train)

print("\nModelo treinado com sucesso")

#Previsões

Y_pred = modelo.predict(X_test)

print("\nPrimeiras 20 previsões:", Y_pred)

#Precisão

print("Precisão: ", accuracy_score(Y_test,Y_pred))

#Matriz

print("Matriz de Confusão: ", confusion_matrix(Y_test,Y_pred))

#Classificação

print("Relatório de Classificação: ", classification_report(Y_test,Y_pred))

#Probabilidades de fraude

Y_prob = modelo.predict_proba(X_test)[:, 1]

print("\nPrimeiras 10 probabilidades de fraude:")
print(Y_prob[:10])

# Ajustar o threshold para 20% para detetar mais fraudes
threshold = 0.2

# Criar novas previsões
Y_pred_20 = (Y_prob >= threshold).astype(int)

# Avaliar o novo modelo
print("\nResultados com threshold de 20%:")

print(confusion_matrix(Y_test, Y_pred_20))

print(classification_report(Y_test, Y_pred_20))

#Random Forest

modelo_rf = RandomForestClassifier(
    n_estimators=50,
    random_state=42,
    class_weight="balanced",
    n_jobs=1
)

modelo_rf.fit(X_train, Y_train)

print("Random Forest criada com sucesso")

Y_pred_rf = modelo_rf.predict(X_test)

print("Previsão da Random Forest feita com sucesso")


print("Matriz de confusão - Random Forest: ")
print(confusion_matrix(Y_test, Y_pred_rf))

print("Relatório - Random Forest:")
print(classification_report(Y_test, Y_pred_rf))

#Comparar os dois thresholds

Y_prob_rf = modelo_rf.predict_proba(X_test)[:, 1]

threshold_rf = 0.2

Y_pred_rf_20 = (Y_prob_rf >= threshold_rf).astype(int)

print("Matriz de Confusão - Random Forest (Threshold 0.20):")
print(confusion_matrix(Y_test, Y_pred_rf_20))

print("Relatório - Random Forest (Threshold 0.20):")
print(classification_report(Y_test, Y_pred_rf_20))


#Comparação dos modelos

comparacao_modelos = pd.DataFrame({
    "Modelo": [
        "Logistic Regression",
        "Random Forest"
    ],
    "Threshold": [0.2, 0.2],
    "Precision": [0.83, 0.87],
    "Recall": [0.68, 0.81],
    "F1-score": [0.75, 0.84]
})

print("\nComparação dos modelos:")
print(comparacao_modelos)

caminho_resultados = pasta_projeto / "data" / "cleaned" / "comparacao_modelos.csv"

comparacao_modelos.to_csv(caminho_resultados, index=False)

print("Comparacao de modelos guardada!")