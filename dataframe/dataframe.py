import pandas as pd

dados = {
    "nome": ["Alice", "Bob", "Charlie","Gustavo"],
    "idade": [25, 30, 35, 17],
    "cidade": ["São Paulo", "Rio de Janeiro", "Brasília","São Paulo"]
}

df = pd.DataFrame(dados)
print(df)


print(df["nome"])
print (df["idade"]<30)

# puxar valor condicional com as infos completas
print(df[
    df["idade"]<30
         
         ])

#puxar registros da alice
print(df[
    df["nome"] == "Alice"
])

print(df.T)

#gerar estatisticas descritivas
print (df.describe())

#apresenta as primeiras linhas do dataframe
print(df.head(1))

#aplica uma funcao a coluna idade, nesse caso, somar 2 anos a cada idade
df["idade2"] = df["idade"].apply(lambda x: x + 2)
print(df)

#contagem de valor 
print(df["cidade"].value_counts())

#ordenar dados

df.sort_values(by="cidade", ascending=False)
print(df)

#agrupar/calculo de media por naturalidade
media_cidade = df.groupby("cidade")["idade"].mean()
print(media_cidade)