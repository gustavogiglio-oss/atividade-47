import pandas as pd

dados_json = {
    "nome": ["Alice", "Bob", "Charlie","Gustavo"],
    "idade": [25, 30, 35, 17],
    "cidade": ["São Paulo", "Rio de Janeiro", "Brasília","Diadema"]
}
 
df_json = pd.DataFrame(dados_json)

df_json.to_json("dadossemi.json", orient="records", lines=False)