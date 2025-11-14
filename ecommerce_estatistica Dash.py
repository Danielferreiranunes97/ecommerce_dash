import pandas as pd
from dash import Dash, dcc, html
import plotly.express as px
import re

# ==========================
# 1. Ler o CSV
# ==========================
df = pd.read_csv(r'C:\Users\danie\Downloads\ecommerce_estatistica.csv')

# ==========================
# 2. Funções de limpeza
# ==========================

def limpar_numero(valor):
    """Converte strings como 'R$ 50,00', '+50mil', '30k' para número."""
    if isinstance(valor, str):
        v = valor.lower().strip()

        # remover símbolos
        v = v.replace("r$", "").replace("$", "")
        v = v.replace(".", "").replace(",", ".")
        v = v.replace("+", "")

        # tratar "mil" e "k"
        if "mil" in v:
            v = v.replace("mil", "")
            return float(v) * 1000
        if "k" in v:
            v = v.replace("k", "")
            return float(v) * 1000

        # se virar número normalmente
        try:
            return float(v)
        except:
            return None

    return valor


# ==========================
# 3. Aplicar limpeza nas colunas importantes
# ==========================

df["Preço"] = df["Preço"].apply(limpar_numero)
df["Qtd_Vendidos"] = df["Qtd_Vendidos"].apply(limpar_numero)
df["Nota"] = pd.to_numeric(df["Nota"], errors="coerce")

# remover linhas inválidas para gráficos
df = df.dropna(subset=["Preço", "Qtd_Vendidos", "Nota"])


# ==========================
# 4. Criar gráficos
# ==========================

fig1 = px.histogram(df, x="Preço", nbins=30, title="Distribuição dos Preços")

fig2 = px.scatter(
    df, x="Preço", y="Qtd_Vendidos",
    title="Preço x Quantidade Vendida",
    trendline="ols"
)

fig3 = px.box(df, y="Nota", title="Distribuição das Notas dos Produtos")


# ==========================
# 5. Aplicação Dash
# ==========================
app = Dash(__name__)

app.layout = html.Div(style={'padding': '20px'}, children=[
    html.H1("Dashboard Ecommerce", style={'textAlign': 'center'}),

    html.H2("Histograma de Preços"),
    dcc.Graph(id="grafico1", figure=fig1),

    html.H2("Preço x Quantidade Vendida"),
    dcc.Graph(id="grafico2", figure=fig2),

    html.H2("Distribuição das Notas"),
    dcc.Graph(id="grafico3", figure=fig3),
])

# ==========================
# 6. Rodar servidor (Dash 3.x)
# ==========================
if __name__ == "__main__":
    app.run(debug=True)
