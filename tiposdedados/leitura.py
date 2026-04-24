import pandas as pd

df_excel = pd.read_excel("tiposdedados/dadosestruturados.xlsx" , sheet_name="planilha estruturada")

print(df_excel)