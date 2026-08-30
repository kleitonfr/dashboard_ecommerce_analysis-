import plotly.express as px
import pandas as pd
from dash import Dash, dcc, html

df = pd.read_csv('data/row/ecommerce_estatistica.csv')

def cria_graficos(df):
    # Gráfico de dispersão: Preço x Quantidade Vendida
    fig = px.scatter(df, x='Preço', y='Qtd_Vendidos_Cod', color='Gênero', hover_data=['Marca'], title='Dispersão: Preço x Quantidade Vendida')

    # Gráfico histograma: Distribuição de Notas
    fig1 = px.histogram(df, x='Nota', nbins=10, title='Distribuição de Notas')

    # Mapa de Correlação
    corr = df[['Preço', 'Desconto', 'N_Avaliações']].corr()

    fig2 = px.imshow(corr, text_auto=True, color_continuous_scale='RdBu_r', title='Mapa de Correlação entre Preço, Desconto e Avaliações')

    # Gráfico de barras: Distribuição de Produtos por Marca
    contagem_marca = df['Marca'].value_counts().reset_index(name='Contagem')

    fig3 = px.bar(contagem_marca, x='Marca', y='Contagem', title='Distribuição de Produtos por Marca')
    fig3.update_layout(xaxis_tickangle=-45)

    # Gráfico de pizza: Distribuição de Gêneros
    contagem_genero = df['Gênero'].value_counts().reset_index(name='Contagem')

    fig4 = px.pie(contagem_genero, names='Gênero', values='Contagem', title='Distribuição de Gêneros')

    # Gráfico de dispersão: Material x Preço
    fig5 = px.scatter(df,x='Material_Cod',y='Preço',title='Relação entre Material e Preço',labels={'Material_Cod': 'Material','Preço': 'Preço'},opacity=0.5)

    return fig, fig1, fig2, fig3, fig4, fig5


def cria_app(df):
    fig, fig1, fig2, fig3, fig4, fig5 = cria_graficos(df)

    app = Dash(__name__)

    app.layout = html.Div([
        dcc.Graph(figure=fig),
        dcc.Graph(figure=fig1),
        dcc.Graph(figure=fig2),
        dcc.Graph(figure=fig3),
        dcc.Graph(figure=fig4),
        dcc.Graph(figure=fig5)
    ])
    return app

if __name__ == '__main__':
    app = cria_app(df)
    app.run(debug=True, port=8050)