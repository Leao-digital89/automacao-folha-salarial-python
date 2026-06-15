import pandas as pd

# Caminho correto do arquivo Excel
caminho_arquivo = r"C:\Users\silva\Documents\Python Test\Pasta1.xlsx"

# Ler a planilha
df = pd.read_excel(caminho_arquivo, sheet_name="Plan1")

# Cálculos
df["INSS R$"] = df["Salário Bruto"] * df["INSS"]
df["Gratificação R$"] = df["Salário Bruto"] * df["Gratificação"]
df["Salário Líquido"] = df["Salário Bruto"] + df["Gratificação R$"] - df["INSS R$"]

# Formatação (2 casas decimais)
df["INSS R$"] = df["INSS R$"].round(2)
df["Gratificação R$"] = df["Gratificação R$"].round(2)
df["Salário Líquido"] = df["Salário Líquido"].round(2)

# Salvar no Excel
df.to_excel(caminho_arquivo, sheet_name="Plan1", index=False)

print("Planilha atualizada com sucesso!")
import pandas as pd

# Caminho correto do arquivo Excel
caminho_arquivo = r"C:\Users\silva\Documents\Python Test\Pasta1.xlsx"

# Ler a planilha
df = pd.read_excel(caminho_arquivo, sheet_name="Plan1")

# Cálculos
df["INSS R$"] = df["Salário Bruto"] * df["INSS"]
df["Gratificação R$"] = df["Salário Bruto"] * df["Gratificação"]
df["Salário Líquido"] = df["Salário Bruto"] + df["Gratificação R$"] - df["INSS R$"]

# Formatação (2 casas decimais)
df["INSS R$"] = df["INSS R$"].round(2)
df["Gratificação R$"] = df["Gratificação R$"].round(2)
df["Salário Líquido"] = df["Salário Líquido"].round(2)

# Salvar no Excel
df.to_excel(caminho_arquivo, sheet_name="Plan1", index=False)

print("Planilha atualizada com sucesso!")
