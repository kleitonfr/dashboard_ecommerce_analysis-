# Dashboard Ecommerce Analysis

Dashboard interativo para análise de dados de e-commerce, desenvolvido em Python utilizando **Dash**, **Plotly** e **Pandas**.

O projeto foi desenvolvido como parte de um projeto acadêmico para análise e visualização de dados. A aplicação apresenta diferentes visualizações para explorar características dos produtos, como preço, notas, avaliações, descontos, marcas, gêneros e materiais.

## 📊 Visualizações

O dashboard apresenta:

- Dispersão entre preço e quantidade vendida;
- Distribuição das notas dos produtos;
- Mapa de correlação entre preço, desconto e número de avaliações;
- Distribuição de produtos por marca;
- Distribuição dos produtos por gênero;
- Relação entre material e preço.

## 🛠️ Tecnologias utilizadas

- **Python** — linguagem utilizada no desenvolvimento;
- **Pandas** — leitura, tratamento e análise dos dados;
- **Plotly** — criação das visualizações interativas;
- **Dash** — desenvolvimento da aplicação web do dashboard;
- **NumPy / SciPy / Statsmodels** — utilizados no ambiente de análise conforme as necessidades do projeto.

## 📁 Estrutura do projeto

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

O arquivo `dashboard.py` carrega os dados a partir de:

```text
data/row/ecommerce_estatistica.csv
```

## 🚀 Como executar localmente

### 1. Pré-requisitos

É necessário ter o **Python 3** instalado no computador.

Você pode verificar a instalação executando:

```bash
python --version
```

### 2. Clonar o repositório

```bash
git clone https://github.com/kleitonfr/dashboard_ecommerce_analysis.git
```

Entre na pasta do projeto:

```bash
cd dashboard_ecommerce_analysis
```

### 3. Criar um ambiente virtual

Recomenda-se utilizar um ambiente virtual para manter as dependências do projeto isoladas.

No Windows:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Git Bash:

```bash
source .venv/Scripts/activate
```

Ou no Prompt de Comando (CMD):

```cmd
.venv\Scripts\activate
```

### 4. Instalar as dependências

Com o ambiente virtual ativado, instale as bibliotecas necessárias:

```bash
pip install dash plotly pandas numpy scipy statsmodels
```

> Caso o projeto possua um arquivo `requirements.txt`, também é possível instalar as dependências utilizando `pip install -r requirements.txt`.

### 5. Executar o dashboard

Na raiz do projeto, execute:

```bash
python script/dashboard.py
```

Após iniciar a aplicação, o Dash ficará disponível localmente em:

```text
http://127.0.0.1:8050/
```

Abra esse endereço no navegador para visualizar o dashboard.

## 🔎 Análise dos dados

O arquivo `script/analise-dados.py` contém etapas de exploração e preparação dos dados. Entre os tratamentos realizados estão estatísticas descritivas e transformações de variáveis utilizadas nas visualizações do dashboard.

O conjunto de dados utilizado possui informações como:

- título do produto;
- nota;
- número de avaliações;
- desconto;
- marca;
- material;
- gênero;
- temporada;
- quantidade vendida;
- preço.

## 📌 Observações

A pasta `.venv` não faz parte do repositório e deve permanecer fora do controle de versão. O ambiente virtual deve ser criado localmente e as dependências instaladas conforme as instruções acima.

## 👨‍💻 Autor

**Kleiton Ferreira**

GitHub: [@kleitonfr](https://github.com/kleitonfr)
