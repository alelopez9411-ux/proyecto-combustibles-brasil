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
    hover_name="estado",
    hover_data={"gasolina": ":.2f", "etanol": ":.2f", "est_etanol": True, "relacion": ":.1f", "estado": False},
    labels={"gasolina": "Gasolina R$/L", "etanol": "Etanol R$/L", "est_etanol": "Estaciones con etanol", "relacion": "Relación %"},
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

fig.update_layout(clickmode="event+select")

st.markdown("**Haz clic en un estado del mapa** (o elígelo en la lista) para ver su ficha.")
evento = st.plotly_chart(
    fig, use_container_width=True, on_select="rerun", selection_mode="points", key="mapa"
)

# Estado elegido: el del clic si existe; si no, el de la lista
lista = sorted(por_estado["estado"])
clic = None
if evento and evento.selection.points:
    clic = evento.selection.points[0].get("location")

elegido = st.selectbox(
    "Estado",
    lista,
    index=lista.index(clic) if clic in lista else lista.index("SP"),
)

# Ficha del estado
fila = por_estado[por_estado["estado"] == elegido].iloc[0]
historial = estado_mes[estado_mes["estado"] == elegido]

st.subheader(f"Ficha de {elegido}")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Gasolina (R$/L)", f"{fila['gasolina']:.2f}")
c2.metric("Etanol (R$/L)", f"{fila['etanol']:.2f}")
if pd.isna(fila["relacion"]):
    c3.metric("Relación etanol/gasolina", "sin dato confiable")
else:
    c3.metric("Relación etanol/gasolina", f"{fila['relacion']:.1f} %")
c4.metric("Estaciones con etanol", int(fila["est_etanol"]))

fig2 = px.line(
    historial, x="mes", y=["gasolina", "etanol"], markers=True,
    labels={"mes": "Mes de 2026 (1 = enero)", "value": "R$ por litro", "variable": "Producto"},
)
fig2.update_layout(template="plotly_dark", height=350, title=f"Evolución mensual en {elegido}")
st.plotly_chart(fig2, use_container_width=True)
