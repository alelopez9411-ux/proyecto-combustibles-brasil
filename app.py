import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Combustibles en Brasil", page_icon="⛽", layout="wide")


@st.cache_data
def cargar_datos():
    por_estado = pd.read_csv("data/por_estado.csv")
    estado_mes = pd.read_csv("data/estado_mes.csv")
    with open("data/brasil.geojson") as f:
        brasil = json.load(f)
    return por_estado, estado_mes, brasil


por_estado, estado_mes, brasil = cargar_datos()

st.title("⛽ Combustibles en Brasil")
st.caption(
    "Precios de gasolina y etanol en estaciones de servicio (ANP, enero a julio de 2026). "
    "Relación etanol/gasolina: por debajo de ~70 % el etanol suele compensar."
)

# Mapa: estados con muestra suficiente
con_dato = por_estado.dropna(subset=["relacion"])
fig = px.choropleth(
    con_dato,
    geojson=brasil,
    locations="estado",
    featureidkey="properties.sigla",
    color="relacion",
    color_continuous_scale="Tealgrn",
    hover_data={"gasolina": True, "etanol": True, "est_etanol": True, "estado": False},
)

# Capa gris: estados con menos de 20 estaciones que venden etanol
sin_dato = por_estado[por_estado["relacion"].isna()]
fig.add_trace(
    go.Choropleth(
        geojson=brasil,
        locations=sin_dato["estado"],
        featureidkey="properties.sigla",
        z=[1] * len(sin_dato),
        colorscale=[[0, "#555555"], [1, "#555555"]],
        showscale=False,
        customdata=sin_dato[["est_etanol"]],
        hovertemplate="<b>%{location}</b><br>Sin dato confiable<br>Estaciones con etanol: %{customdata[0]}<extra></extra>",
    )
)

fig.update_geos(fitbounds="locations", visible=False)
fig.update_layout(template="plotly_dark", height=600, margin=dict(l=0, r=0, t=10, b=0))

st.plotly_chart(fig, use_container_width=True)
