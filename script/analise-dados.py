import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
df = pd.read_csv('data/row/ecommerce_estatistica.csv')


# Produtos mais caros vendem mais ou menos?
print(df[['Preço', 'Qtd_Vendidos_Cod']].corr(method='pearson')) #corr muito franco
print()

# Produtos com notas maiores vendem mais ou menos?
print(df[['Nota', 'Qtd_Vendidos_Cod']].corr(method='pearson')) #corr muito franco
print()

# O desconto influencia as vendas?
print(df[['Desconto', 'Qtd_Vendidos_Cod']].corr(method='pearson')) #corr muito franco
print()

# Quais marcas vendem mais?
print(df.groupby('Marca')['Qtd_Vendidos_Cod'].sum().sort_values(ascending=False))
print()