<p align="center"><img src="docs/img/banner_combustibles.svg" alt="Combustibles en Brasil" width="100%"></p>


# ⛽ Combustibles en Brasil: ¿por qué el mismo litro cuesta distinto según dónde estés?

![Relación etanol/gasolina por estado](docs/img/mapa_relacion_etanol.png)

**[📊 Ver dashboard interactivo](https://alelopez9411-ux.github.io/proyecto-combustibles-brasil/)** · **[🚀 Ver app en vivo](https://proyecto-combustibles-brasil.streamlit.app)**

Proyecto de análisis de datos con **Python, SQL, estadística, machine learning y Excel** sobre más de **340.000 precios reales** de gasolina y etanol en estaciones de servicio de Brasil (enero a julio de 2026). Los datos vienen de la agencia reguladora **ANP** y se cruzan con el **dólar, la Selic y el IPCA** del Banco Central de Brasil, y con **153.994 precios de diésel** para mirar la logística.

> **Pregunta central:** ¿qué explica la diferencia de precio de los combustibles entre regiones, marcas y meses, y qué relación tiene con la economía y la logística?

**Resumen en tres líneas**
- La **ubicación pesa mucho más que la marca**: entre estados la gasolina varía R$ 1,13 por litro; entre marcas, R$ 0,22.
- El **etanol se volvió más conveniente**: su relación con la gasolina pasó de 74,4 % en enero a 65,6 % en julio.
- Una correlación del **−0,79** entre dólar y gasolina resultó ser **tendencia**: con cambios mensuales cae a **−0,08**.

> Estado: terminado en 7 fases (abajo). Pendiente: dashboard en Power BI y presentación.

---

## Fase 1: carga, limpieza y exploración

**Pregunta de negocio:** ¿cuánto cambia el precio entre estados, marcas y meses?

**Datos:** 7 archivos CSV mensuales de ANP (enero a julio de 2026), con nombres inconsistentes, separador `;` y decimal con coma. No se incluyen en el repositorio por su tamaño.

**Cómo se hizo**
1. Unión de los 7 archivos: **340.473 filas**, verificadas contra el total esperado.
2. Limpieza: columnas 100 % vacías (`Valor de Compra`) y casi vacías (`Complemento`) eliminadas, y fechas convertidas.
3. **Comparaciones justas:** enero vs. julio calculado solo en las **400 ciudades presentes en ambos meses**, para que los cambios en la muestra no distorsionen el resultado.
4. **SQL (SQLite):** consultas con `GROUP BY`, `HAVING`, `IN`, `LIKE`, `COUNT(DISTINCT)` y `CASE WHEN` para comparar estados, marcas y productos.

### Resultados

![Gasolina por estado](docs/img/ranking_gasolina_estados.png)

| # | Hallazgo | Dato |
|---|----------|------|
| 1 | **La ubicación pesa mucho más que la marca** | Entre estados, la gasolina varía **R$ 1,13 por litro** (Acre 7,47 vs. Minas Gerais 6,34, un 18 % más cara). Entre marcas, la diferencia es de **R$ 0,22** |
| 2 | **Los estados más caros están en la Amazonía** | 4 de los 5 estados con la gasolina más cara son de la región Norte (AC, RR, AM, RO). Hipótesis por validar: costo logístico |
| 3 | **Una variable de confusión cambia la conclusión** | Sabbá parece la marca más cara a nivel nacional, pero **comparada en los mismos estados donde opera** queda entre las más baratas |

**Limitaciones de la Fase 1:** son 7 meses; los precios vienen de una encuesta por muestreo de ANP (no un censo); los promedios son simples, no ponderados por ventas. Acre y Roraima tienen pocas estaciones.

---

## Fase 2: cruce con la economía (dólar, Selic, IPCA)

**Pregunta de negocio:** ¿se mueven los precios con el dólar o con la inflación?

**Datos:** Banco Central de Brasil (SGS): dólar (serie 1), IPCA (serie 433) y Selic (serie 432), llevados a promedio mensual.

![Evolución mensual](docs/img/evolucion_mensual.png)

| Mes | Etanol | Gasolina | Aditivada | Dólar (R$) |
|-----|-------:|---------:|----------:|-----------:|
| Ene | 4,71 | 6,33 | 6,53 | 5,34 |
| Feb | 4,77 | 6,31 | 6,51 | 5,20 |
| Mar | 4,86 | 6,60 | 6,79 | 5,23 |
| Abr | 4,87 | 6,76 | 6,96 | 5,03 |
| May | 4,61 | 6,68 | 6,88 | 4,98 |
| Jun | 4,45 | 6,66 | 6,86 | 5,13 |
| Jul | 4,34 | 6,62 | 6,81 | 5,11 |

### Una correlación que era tendencia

![Correlación dólar–gasolina](docs/img/correlacion_dolar.png)

Dólar y gasolina mostraban una correlación de **−0,79 en niveles**, pero al comparar **cambios mensuales** (`diff()`) cae a **−0,08**. Con 7 meses, no hay evidencia de relación: eran dos series con tendencias opuestas.

**Limitaciones de la Fase 2:** con n = 7 meses, solo un |r| mayor a 0,75 aproximadamente sería llamativo. El IPCA incluye los combustibles, así que compararlo con su precio es en parte circular. Las correlaciones se reportan como descripción, no como explicación.

---

## Fase 3: mapas y el etanol

**Pregunta de negocio:** ¿dónde conviene más cargar etanol? (regla práctica: cuando cuesta menos del 70 % de la gasolina).

![Mapa de gasolina por estado](docs/img/mapa_gasolina.png)

![Relación etanol/gasolina por estado](docs/img/relacion_mensual.png)

La relación etanol/gasolina pasó de **74,4 % en enero a 65,6 % en julio**, cruzando el umbral del 70 % en mayo.

![Ranking de la relación por estado](docs/img/ranking_relacion_etanol.png)

- Donde más compensa el etanol (centro-sur): **MT 64,3 %, SP 65,6 %, MS 65,9 % y PR 68,2 %**.
- Donde menos compensa: **MA 80,4 % y RN 82,3 %**.

**Regla de muestra mínima:** la relación solo se calcula en estados con **al menos 20 estaciones que venden etanol**. Quedan en gris **Acre (17), Roraima (10) y Amapá (5)**. En Amapá, por ejemplo, la relación daba 91,2 % pero se apoyaba en solo 5 estaciones. El umbral de 20 es un criterio del análisis, no una regla estadística formal.

**Limitaciones de la Fase 3:** son promedios por estado, que esconden diferencias entre ciudades; el umbral de 20 estaciones es una decisión propia.

---

## Fase 4: modelo de machine learning

**Pregunta:** ¿cuánto del precio se puede predecir sabiendo solo *dónde* (estado, municipio) y *quién* (bandera)?

**Método:** regresión Ridge con variables categóricas (one-hot), entrenada con **enero a mayo** (90.535 registros) y evaluada con **junio y julio** (39.266), meses que el modelo nunca vio. Métrica: error absoluto medio (MAE) en R$ por litro, comparada contra líneas base simples.

![Error del modelo](docs/img/modelo_error.png)

| Variables usadas | Error (R$/L) |
|---|---:|
| Promedio de Brasil (base) | 0,317 |
| Solo bandera | 0,310 |
| Solo estado (base) | 0,264 |
| Estado + bandera | 0,259 |
| Solo municipio | 0,220 |
| Municipio + bandera | **0,214** |

**Lecturas**
- El modelo reduce el error un **19 %** frente a la base por estado y un **33 %** frente al promedio de Brasil.
- **El municipio pesa más que el estado**, y la **bandera casi no aporta** (menos de 0,006 R$/L sobre la ubicación).
- Incluir el mes como número **empeoró** el error (0,344): la tendencia de enero a abril se extrapoló mal a junio y julio. Se retiró del modelo.

**Limitaciones de la Fase 4:** son asociaciones, no causas; "municipio" agrupa factores que no medimos (distancia a refinerías, competencia, impuestos locales); la bandera y la ubicación están entrelazadas; solo hay 7 meses y 2 de prueba; el error incluye el cambio general de nivel de precios entre periodos; no se probaron modelos no lineales.

---

## Fase 5: logística, diésel vs gasolina

**Pregunta:** ¿los estados donde la gasolina es cara también tienen el diésel caro, algo que apuntaría a un costo de mover mercancía?

**Datos:** **153.994 registros de diésel** (7 archivos mensuales, total verificado contra la suma de cada archivo): DIESEL S10 (90.433), DIESEL (53.681) y GNV (9.880; se excluyó por estar en otra unidad de medida).

![Diésel vs gasolina](docs/img/diesel_vs_gasolina.png)

| Muestra | Estados | Pearson | Spearman |
|---|---:|---:|---:|
| Todos los estados | 27 | 0,72 | 0,54 |
| Solo estados con ≥20 estaciones de diésel | 25 | 0,54 | 0,42 |

**Lectura honesta:** la relación es positiva pero **baja bastante al exigir muestra mínima** (se salen Acre y Roraima, con 19 y 14 estaciones), así que parte de la fuerza venía de estados con pocos datos.

**Limitaciones de la Fase 5:** es una **asociación entre promedios de 27 estados**, no una prueba de que el costo logístico cause el precio.

---

## Fase 6: Excel

El libro [`combustibles_excel_v2.xlsx`](combustibles_excel_v2.xlsx) resume el análisis con **tablas de Excel, fórmulas** (`INDEX/MATCH`, `SUMIFS`, `AVERAGEIFS`, `CORREL`, `RANK`), **formato condicional**, una **ficha por estado** con lista desplegable y tres gráficos. La regla de ≥20 estaciones está hecha con fórmulas.

## Fase 7: dashboard y app interactivos

- **[Dashboard interactivo](https://alelopez9411-ux.github.io/proyecto-combustibles-brasil/)** (HTML + Chart.js, publicado con GitHub Pages): mapa de estados, ficha por estado, rankings, modelo y correlaciones.
- **[App en Streamlit](https://proyecto-combustibles-brasil.streamlit.app)**: mapa con clic en un estado y ficha con su evolución mensual.

---

## Estructura

```
proyecto-combustibles-brasil/
├── README.md
├── app.py                          # app de Streamlit
├── index.html                      # dashboard (GitHub Pages)
├── combustibles_excel_v2.xlsx
├── requirements.txt
├── notebooks/
│   └── 01_combustibles_exploracion.ipynb   # carga, limpieza, macro, SQL y mapas
├── data/                           # tablas resumen y malla de estados (no los datos crudos)
└── docs/img/                       # gráficas de este README
```

## Cómo reproducirlo

1. Descargar los CSV mensuales de ANP (enlace abajo) y las series del Banco Central.
2. Abrir el cuaderno en Google Colab, ajustar las rutas y ejecutar las celdas en orden.
3. App local: `pip install -r requirements.txt` y `streamlit run app.py`.

## Fuentes de datos

- **ANP**, series históricas de precios de combustibles (datos semanales agrupados mensualmente, 2026): <https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsan/2026>
- **Banco Central de Brasil (SGS)**, dólar (serie 1), IPCA (serie 433) y Selic (serie 432): <https://dadosabertos.bcb.gov.br>
- **IBGE**, malla geográfica de estados: <https://servicodados.ibge.gov.br/api/v3/malhas/paises/BR>

## Limitaciones generales

- Son **7 meses** de datos. Sirven para comparar regiones y marcas, **no** para afirmar tendencias de largo plazo ni relaciones de causa con variables macroeconómicas.
- Los precios provienen de una **encuesta por muestreo** de ANP, no de un censo de estaciones. Según la prensa, ANP ha recortado la cobertura de la encuesta en 2024 y 2025, por lo que las comparaciones entre periodos deben hacerse sobre las **mismas ciudades**.
- Los promedios son simples, no ponderados por ventas.
- Las correlaciones se reportan como descripción, no como explicación.

## Hoja de ruta

- [x] **Fase 1:** carga, limpieza y exploración con SQL
- [x] **Fase 2:** cruce con dólar, Selic e IPCA
- [x] **Fase 3:** mapas y relación etanol/gasolina
- [x] **Fase 4:** modelo de machine learning
- [x] **Fase 5:** logística (diésel)
- [x] **Fase 6:** Excel
- [x] **Fase 7:** dashboard y app interactivos
- [ ] Dashboard en Power BI
- [ ] Presentación del proyecto

## Herramientas

Python (pandas, NumPy, scikit-learn, Plotly, SciPy) · SQL (SQLite) · Google Colab · Streamlit · Excel · HTML + Chart.js · GitHub Pages

---

👩‍💻 **Autora:** María Alejandra López · Analista de datos · [GitHub](https://github.com/alelopez9411-ux) · [LinkedIn](https://www.linkedin.com/in/maria-alejandra-lopez-datos)
