import plotly.express as px
import pandas as pd
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv('data/row/ecommerce_estatistica.csv')

generos = df['Gênero'].unique()
options_generos = [{'label': genero, 'value': genero} for genero in generos]


# primeiro inicia o dash
app = Dash(__name__)

#LISTA DE GRÁFICOS FIXOS:

# Gráfico histograma: Distribuição de Notas
fig1 = px.histogram(df, x='Nota', nbins=10, title='Distribuição de Notas')

# Mapa de Correlação
corr = df[['Preço', 'Desconto', 'N_Avaliações']].corr()
fig2 = px.imshow(corr, text_auto=True, color_continuous_scale='RdBu_r', title='Mapa de Correlação entre Preço, Desconto e Avaliações')

# Gráfico de barras: Distribuição de Produtos por Marca
contagem_marca = df['Marca'].value_counts().reset_index(name='Contagem')
fig3 = px.bar(contagem_marca, x='Marca', y='Contagem', title='Distribuição de Produtos por Marca')


# Gráfico de pizza: Distribuição de Gêneros
contagem_genero = df['Gênero'].value_counts().reset_index(name='Contagem')
fig4 = px.pie(contagem_genero, names='Gênero', values='Contagem', title='Distribuição de Gêneros')

# Gráfico de dispersão: Material x Preço
fig5 = px.scatter(df,x='Material_Cod',y='Preço',title='Relação entre Material e Preço',labels={'Material_Cod': 'Material','Preço': 'Preço'},opacity=0.5)


# Layout do Dash
app.layout = html.Div([
    html.H1('Dashboard de Análise de Dados de E-commerce', style={'textAlign': 'center'}),
    html.Div([
        html.Label('Selecione os Gêneros:'),
        dcc.Dropdown(
            id='dropdown-generos',
            options=options_generos,
            value=generos,
            multi=True
        )
    ], style={'width': '50%', 'margin': 'auto'}),
    dcc.Graph(id='scatter-plot'),
    dcc.Graph(figure=fig1),
    dcc.Graph(figure=fig2),
    dcc.Graph(figure=fig3),
    dcc.Graph(figure=fig4),
    dcc.Graph(figure=fig5)
])


# Callback para atualizar o gráfico de dispersão com base na seleção do dropdown
@app.callback(
    Output('scatter-plot', 'figure'),
    Input('dropdown-generos', 'value')
)
def cria_graficos(selecao_generos):

    filtro = df[df['Gênero'].isin(selecao_generos)]

    # Gráfico de dispersão: Preço x Quantidade Vendida
    fig = px.scatter(filtro, x='Preço', y='Qtd_Vendidos_Cod', color='Gênero', hover_data=['Marca'], title='Dispersão: Preço x Quantidade Vendida')
    fig.update_layout(xaxis_title='Preço', yaxis_title='Quantidade Vendida')


    return fig


if __name__ == '__main__':
    app.run(debug=True, port=8050)