import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
df = pd.read_csv('data/row/ecommerce_estatistica.csv')

print(df.head())
print()

# Demonstrando a estatística básica dos dados (dados descritivos):
print(df.describe())
print()

# Demonstrando a estrutura dos dados:
print(df.info())
print()

# Verificando se há valores nulos no DataFrame:
print(df.isnull().sum())
print()

# Tratar dados duplicados, caso existam:
df.drop_duplicates(inplace=True)

# Verificando se ainda existem dados duplicados:
print(df.duplicated().sum())
print()

# Padronizando os textos para minúsculas:
df['Produto'] = df['Produto'].str.lower()
df['Categoria'] = df['Categoria'].str.lower()


# Removendo espaços em branco extras:
df['Material'] = df['Material'].str.strip()