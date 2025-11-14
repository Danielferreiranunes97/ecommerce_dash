# Ecommerce Dash

Descrição Completa do Código ecommerce_estatistica Dash.py

Este código cria um dashboard interativo usando Dash, Plotly e Pandas para visualizar dados estatísticos de produtos de e-commerce. Ele realiza três etapas principais: leitura dos dados, limpeza e preparação, e construção da aplicação web com gráficos interativos.

1. Leitura do arquivo CSV
df = pd.read_csv(r'C:\Users\danie\Downloads\ecommerce_estatistica.csv')


O programa lê o arquivo ecommerce_estatistica.csv e carrega seus dados em um DataFrame do Pandas, que será usado para as análises e visualizações.

2. Limpeza e padronização dos dados

O código define uma função chamada limpar_numero:

def limpar_numero(valor):

Função da limpeza:

Transformar textos como:

"R$ 50,00"

"+50mil"

"30k"

"10.000"

"25,90"

em valores numéricos reais (float).

O que a função faz:

Converte tudo para minúsculas e remove espaços.

Remove símbolos como R$, $, ., ,.

Interpreta palavras como “mil” ou “k” e multiplica por 1000.

Tenta converter o valor final para float.

Retorna None se não puder converter.

Depois ela é aplicada em colunas importantes:

df["Preço"] = df["Preço"].apply(limpar_numero)
df["Qtd_Vendidos"] = df["Qtd_Vendidos"].apply(limpar_numero)
df["Nota"] = pd.to_numeric(df["Nota"], errors="coerce")


E linhas que ainda tiverem valores inválidos são removidas:

df = df.dropna(subset=["Preço", "Qtd_Vendidos", "Nota"])


Isso garante que os gráficos não quebrem.

📊 3. Criação dos gráficos
Histograma dos preços
fig1 = px.histogram(df, x="Preço", nbins=30, title="Distribuição dos Preços")


Mostra como os preços estão distribuídos.

Dispersão entre Preço x Quantidade Vendida
fig2 = px.scatter(
    df, x="Preço", y="Qtd_Vendidos",
    title="Preço x Quantidade Vendida",
    trendline="ols"
)


Com uma linha de tendência (OLS) para ver o comportamento da relação.

Boxplot das notas
fig3 = px.box(df, y="Nota", title="Distribuição das Notas dos Produtos")


Mostra a variação e possíveis outliers das notas dos produtos.

4. Construção da aplicação Dash
app = Dash(__name__)


Define a aplicação web.

O layout contém:

Um título

Três gráficos organizados em blocos

Cada gráfico mostrado com dcc.Graph

app.layout = html.Div(style={'padding': '20px'}, children=[
    html.H1("Dashboard Ecommerce"),
    ...
    dcc.Graph(id="grafico1", figure=fig1),
    dcc.Graph(id="grafico2", figure=fig2),
    dcc.Graph(id="grafico3", figure=fig3),
])

5. Execução do servidor
if __name__ == "__main__":
    app.run(debug=True)


Isso coloca o dashboard no ar em:

http://127.0.0.1:8050/

Resumo final (ideal para colocar em relatório)

O código lê dados de um arquivo CSV, realiza a limpeza de valores numéricos escritos em formatos variados (como “+50mil” e “R$ 20,90”), e gera visualizações interativas utilizando Plotly.
Em seguida, constrói um dashboard com três gráficos (histograma, dispersão e boxplot) dentro de uma aplicação web criada com o framework Dash.
O servidor local permite visualizar e interagir com os gráficos diretamente no navegador.