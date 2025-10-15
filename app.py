import streamlit as st
import pandas as pd

st.title("Meu Primeiro App com Streamlit")
st.markdown("> Utilizando a biblioteca Streamlit para testes exploratórios")

st.markdown("### Sobre o Streamlit")
st.markdown("O **Streamlit** é uma biblioteca de código aberto que facilita a criação e o desenvolvimento de aplicações web em Python. Com ele, a criação de aplicações se torna rápida e intuitiva. É amplamente utilizado para criar *dashboards* e *visualizações de dados*.")

st.markdown("---")

st.markdown("### Exemplo Simples de Tabela usando *Streamlit*")
st.caption("Uso do st.table() para gerar uma tabela.")

st.table({
    "Vantagens": [
        "Fácil de usar",
        "Rápido desenvolvimento",
        "Integração com bibliotecas populares",
        "Atualização em tempo real"
    ],
    "Desvantagens": [
        "Limitações de personalização",
        "Desempenho em aplicações complexas",
        "Comunidade menor comparada a outros frameworks",
        "--"
    ]
})

st.markdown("---")

st.markdown("### Exemplos Simples de Gráfico usando *Streamlit*")
st.caption("Uso do st.line_chart() para gerar um gráfico simples e interativo.")

st.markdown("O primeiro exemplo demonstra um script :orange[interativo] para plotar três pontos em um gráfico cartesiano.")

st.markdown("### Defina os pontos (x, y)")
st.markdown("Por padrão, os pontos são definidos como:")
st.code("""
X1, Y1 = (0, 0)
X2, Y2 = (1, 1)
X3, Y3 = (2, 2)
""", language='python')

st.markdown("#### Insira os valores abaixo:")

col1, col2 = st.columns(2)

with col1:
    x1 = st.number_input("Coordenada X1", value=0.0, step=0.10)
    x2 = st.number_input("Coordenada X2", value=1.0, step=0.10)
    x3 = st.number_input("Coordenada X3", value=2.0, step=0.10)

with col2:
    y1 = st.number_input("Coordenada Y1", value=0.0, step=0.10)
    y2 = st.number_input("Coordenada Y2", value=1.0, step=0.10)
    y3 = st.number_input("Coordenada Y3", value=2.0, step=0.10)

x_vals = [x1, x2, x3]
y_vals = [y1, y2, y3]

def verificar_repetidos(lista):
    def simplificar(num):
        return int(num) if num.is_integer() else round(num, 1)
    iguais = []

    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if simplificar(lista[i]) == simplificar(lista[j]):
                iguais.append(simplificar(lista[i]))
    return len(iguais) > 0

if verificar_repetidos(x_vals):
    st.warning("Os valores de X analisados não podem se repetir! Verifique os dados inseridos.")
else:
    st.subheader("Gráfico dos Pontos Conectados")
    st.line_chart({"x": x_vals, "y": y_vals}, x="x", y="y")

st.markdown("Se houver valores repetidos no eixo **X**, o gráfico de linha não será exibido. Isso acontece devido à limitação imposta para fins de experiencia do st.warning.")

st.markdown("---")
st.markdown("## Análise de Competitividade entre produtos (Produtos A, B, C)")

st.markdown("""
Tabela informativa sobre as categorias do segundo exemplo. 
Para esse exemplo, vamos considerar três metricas de aceitação para diferentes produtos.
""")

st.caption("Comparação de preferência, qualidade e média de aprovação de cada produto.")

info_categorias = {
    "Produto": ["A", "B", "C"],
    "Descrição sob Produto": [
        "Alta qualidade, custo de produção elevado; premium",
        "Qualidade média, custo de produção moderado; custo-benefício",
        "Baixa qualidade, custo de produção baixo; acessível"
    ]
}
st.table(info_categorias)

st.markdown("---")

st.markdown("### Insira os dados de cada categoria")
produtos = ["A", "B", "C"]
preferencias = []
qualidade = []
aprovacao = []

for cla in produtos:
    st.subheader(f"Produto {cla}")
    col1, col2, col3 = st.columns(3)
    with col1:
        pref = st.number_input(f"Preferência ({cla})", min_value=0.0, max_value=10.0, step=0.1, key=f"pref_{cla}")
    with col2:
        qual = st.number_input(f"Qualidade ({cla})", min_value=0.0, max_value=10.0, step=0.1, key=f"qual_{cla}")
    with col3:
        apr = st.number_input(f"Média de aprovação ({cla})", min_value=0.0, max_value=10.0, step=0.1, key=f"apr_{cla}")
    preferencias.append(pref)
    qualidade.append(qual)
    aprovacao.append(apr)

st.markdown("---")

st.markdown("### Tabela resumo dos dados inseridos")
st.caption("Foi utilizado a biblioteca pandas para estruturar os dados em formato tabular.")
df = pd.DataFrame({
    "Produto": produtos,
    "Preferência": preferencias,
    "Qualidade": qualidade,
    "Média de Aprovação": aprovacao
})
st.table(df)

st.markdown("---")
st.subheader("Gráfico comparativo entre os produtos")
st.caption("Visualização das três métricas dos produtos A–C.")

st.line_chart(df.set_index("Produto"))

st.markdown("---")
st.markdown("### Considerações finais")
st.markdown("Este exemplo mostra como é possível combinar a criação de gráficos simples "
            "com análises personalizadas em múltiplas categorias, utilizando apenas o **Streamlit**.")
