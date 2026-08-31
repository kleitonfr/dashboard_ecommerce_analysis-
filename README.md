# Dashboard Ecommerce Analysis

Projeto de análise e visualização de dados de produtos de e-commerce desenvolvido em Python.

## Sobre o projeto

O projeto utiliza um conjunto de dados de produtos de e-commerce e apresenta análises exploratórias e visualizações interativas.

A análise realizada no projeto investiga, entre outros pontos:

- relação entre preço e quantidade vendida;
- relação entre nota e quantidade vendida;
- relação entre desconto e quantidade vendida;
- quantidade de vendas agrupada por marca.

O dashboard apresenta seis visualizações interativas:

1. Dispersão entre **Preço** e **Quantidade Vendida**, diferenciada por gênero;
2. Histograma da **Distribuição de Notas**;
3. Mapa de correlação entre **Preço, Desconto e Número de Avaliações**;
4. Distribuição de produtos por **Marca**;
5. Distribuição de produtos por **Gênero**;
6. Relação entre **Material** e **Preço**.

As análises e os gráficos estão implementados nos arquivos `script/analise-dados.py` e `script/dashboard.py`.

## Tecnologias utilizadas

As bibliotecas utilizadas diretamente pelos scripts do projeto são:

- [Python](https://www.python.org/)
- [Pandas](https://pandas.pydata.org/)
- [Plotly](https://plotly.com/python/)
- [Dash](https://dash.plotly.com/)

## Estrutura do projeto

```text
Dashboard_ecommerce/
├── data/
│   └── row/
│       └── ecommerce_estatistica.csv
├── script/
│   ├── analise-dados.py
│   └── dashboard.py
├── .gitignore
└── README.md
```

O dashboard lê o arquivo de dados localizado em:

```text
data/row/ecommerce_estatistica.csv
```

## Requisitos

- Python 3 instalado;
- Git instalado para clonar o repositório.

## Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/kleitonfr/dashboard_ecommerce_analysis.git
cd dashboard_ecommerce_analysis
```

### 2. Crie um ambiente virtual

No Windows:

```bash
python -m venv .venv
```

### 3. Ative o ambiente virtual

No Git Bash:

```bash
source .venv/Scripts/activate
```

No CMD:

```cmd
.venv\Scripts\activate
```

### 4. Instale as dependências

Com o ambiente virtual ativado, instale as bibliotecas utilizadas pelo projeto:

```bash
pip install pandas plotly dash
```

## Execução do dashboard

Na raiz do projeto, com o ambiente virtual ativado, execute:

```bash
python script/dashboard.py
```

A aplicação Dash será iniciada localmente na porta `8050`.

Acesse no navegador:

```text
http://127.0.0.1:8050/
```

Para interromper a aplicação, pressione `Ctrl + C` no terminal.

## Análise exploratória

O arquivo `script/analise-dados.py` realiza análises de correlação de Pearson entre algumas variáveis e a quantidade vendida, além de agrupar a quantidade vendida por marca.

Para executar o script de análise:

```bash
python script/analise-dados.py
```

## Dados

O conjunto de dados contém informações como título do produto, nota, número de avaliações, desconto, marca, material, gênero, temporada, avaliações textuais, quantidade vendida e preço. O arquivo também contém variáveis numéricas derivadas utilizadas nas análises e visualizações.

## Observação

O ambiente virtual `.venv` não deve ser versionado. O projeto possui `.venv` no `.gitignore`; o ambiente deve ser criado localmente e as dependências instaladas conforme as instruções deste README.

## Autor

**Kleiton Ferreira**

GitHub: [@kleitonfr](https://github.com/kleitonfr)
