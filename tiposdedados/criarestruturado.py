# dados estruturados
#criacao de arquivos estruturados

#pip install pandas
#pip install openpyxl

import pandas as pd

#estrutura de dicionario
dados_planilha = {
    "nome": ["Alice", "Bob", "Charlie","Gustavo"],
    "idade": [25, 30, 35, 17],
    "cidade": ["São Paulo", "Rio de Janeiro", "Brasília","Diadema"]
}

df_planilha = pd.DataFrame(dados_planilha)

print(df_planilha)