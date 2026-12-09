# ⛽ Combustibles en Brasil: ¿por qué el mismo litro cuesta distinto según dónde estés?

### 🚀 [Ver la app en vivo](https://proyecto-combustibles-brasil.streamlit.app)

Proyecto de análisis de datos con **Python, SQL y estadística** sobre más de **340.000 precios reales** de gasolina y etanol en estaciones de servicio de Brasil (enero a julio de 2026). Los datos vienen de la agencia reguladora ANP y se cruzan con el **dólar, la Selic y el IPCA** del Banco Central de Brasil.

> **Pregunta central:** ¿qué explica la diferencia de precio de los combustibles entre regiones, marcas y meses, y qué relación tiene con la economía y la logística?

---

## 🔎 Hallazgos hasta ahora

| # | Hallazgo | Dato |
|---|----------|------|
| 1 | **La ubicación pesa mucho más que la marca** | Entre estados, la gasolina varía **R$ 1,13 por litro** (Acre 7,47 vs. Minas Gerais 6,34, un 18 % más cara). Entre marcas, la diferencia es de **R$ 0,22** |
| 2 | **Los estados más caros están en la Amazonía** | 4 de los 5 estados con la gasolina más cara son de la región Norte (AC, RR, AM, RO). Hipótesis por validar: costo logístico |
| 3 | **El etanol se volvió más conveniente** | La relación etanol/gasolina pasó de **74,4 % en enero a 65,6 % en julio**, cruzando el umbral práctico del 70 % en mayo |
| 4 | **El etanol compensa más en el centro-sur** | Con la regla de muestra mínima, las relaciones más bajas están en MT (64,3 %), SP (65,6 %), MS (65,9 %) y PR (68,2 %); las más altas, en MA (80,4 %) y RN (82,3 %) |
| 5 | **Una variable de confusión cambia la conclusión** | Sabbá parece la marca más cara a nivel nacional, pero **comparada en los mismos estados donde opera** queda entre las más baratas |
| 6 | **Una correlación llamativa resultó ser tendencia** | Dólar y gasolina mostraban una correlación de −0,79 en niveles, pero al comparar **cambios mensuales** (`diff()`) cae a **−0,08**. Con 7 meses, no hay evidencia de relación; era dos series con tendencia opuesta |

### Precio promedio mensual (R$ por litro)

| Mes | Etanol | Gasolina | Aditivada | Dólar (R$) |
|-----|-------:|---------:|----------:|-----------:|
| Ene | 4,71 | 6,33 | 6,53 | 5,34 |
| Feb | 4,77 | 6,31 | 6,51 | 5,20 |
| Mar | 4,86 | 6,60 | 6,79 | 5,23 |
| Abr | 4,87 | 6,76 | 6,96 | 5,03 |
| May | 4,61 | 6,68 | 6,88 | 4,98 |
| Jun | 4,45 | 6,66 | 6,86 | 5,13 |
| Jul | 4,34 | 6,62 | 6,81 | 5,11 |

---

## 🗺️ Mapas por estado

Mapas coropléticos interactivos con **Plotly** y la malla oficial de estados del IBGE: gasolina promedio por estado y **relación etanol/gasolina** (menor valor = el etanol compensa más; regla práctica del 70 %).

**Regla de muestra mínima:** la relación solo se calcula en estados con **al menos 20 estaciones que venden etanol**. Quedan en gris **Acre (17), Roraima (10) y Amapá (5)**. En Amapá, por ejemplo, la relación daba 91,2 % pero se apoyaba en solo 5 estaciones. El umbral de 20 es un criterio del análisis, no una regla estadística formal.

---
## 🤖 Modelo: ¿qué explica el precio de la gasolina?

**Pregunta:** ¿cuánto del precio se puede predecir sabiendo solo *dónde* (estado, municipio) y *quién* (bandera)?

**Método:** regresión Ridge con variables categóricas (one-hot), entrenada con **enero a mayo** (90.535 registros) y evaluada con **junio y julio** (39.266), meses que el modelo nunca vio. Métrica: error absoluto medio (MAE) en R$ por litro, comparada contra líneas base simples.

| Variables usadas | Error (R$/L) |
|---|---:|
| Promedio de Brasil (base) | 0,317 |
| Solo bandera | 0,310 |
| Solo estado (base) | 0,264 |
| Estado + bandera | 0,259 |
| Solo municipio | 0,220 |
| Municipio + bandera | **0,214** |

**Lecturas:**
- El modelo reduce el error un **19 %** frente a la base por estado y un **33 %** frente al promedio de Brasil.
- **El municipio pesa más que el estado**, y la **bandera casi no aporta** (menos de 0,006 R$/L sobre la ubicación).
- Incluir el mes como número **empeoró** el error (0,344): la tendencia de enero a abril se extrapoló mal a junio y julio. Se retiró del modelo.

**Límites:** son asociaciones, no causas; "municipio" agrupa factores que no medimos (distancia a refinerías, competencia, impuestos locales); la bandera y la ubicación están entrelazadas; solo hay 7 meses y 2 de prueba; el error incluye el cambio general de nivel de precios entre periodos; no se probaron modelos no lineales.

## 🧰 Qué se hizo

1. **Carga de datos reales y desordenados:** 7 archivos CSV mensuales con nombres inconsistentes, separador `;` y decimal con coma.
2. **Limpieza:** columnas 100 % vacías (`Valor de Compra`) y casi vacías (`Complemento`) eliminadas, fechas convertidas, 340.473 filas verificadas contra el total esperado.
3. **Comparaciones justas:** enero vs. julio calculado solo en las **400 ciudades presentes en ambos meses**, para evitar que cambios en la muestra distorsionen el resultado.
4. **SQL (SQLite):** consultas con `GROUP BY`, `HAVING`, `IN`, `LIKE`, `COUNT(DISTINCT)` y `CASE WHEN` para comparar estados, marcas y productos.
5. **Cruce con economía:** dólar (diario), Selic (diaria) e IPCA (mensual) llevados a promedio mensual y comparados con los precios.
6. **Estadística honesta:** correlaciones revisadas contra la tendencia (niveles vs. cambios mensuales) y contra el tamaño de muestra (con n = 7 meses, solo |r| > 0,75 aprox. sería llamativo).
7. **Mapas por estado:** gasolina y relación etanol/gasolina, con control de calidad de la muestra.

---

## 📁 Estructura

```
proyecto-combustibles-brasil/
├── notebooks/
│   └── 01_combustibles_exploracion.ipynb   # carga, limpieza, macro, SQL y mapas
└── README.md
```

## 📥 Fuentes de datos

- **ANP**, Series históricas de precios de combustibles (datos semanales agrupados mensualmente, 2026): <https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsan/2026>
- **Banco Central de Brasil (SGS)**, dólar (serie 1), IPCA (serie 433) y Selic (serie 432): <https://dadosabertos.bcb.gov.br>
- **IBGE**, malla geográfica de estados: <https://servicodados.ibge.gov.br/api/v3/malhas/paises/BR>

Los datos no se incluyen en el repositorio por su tamaño; se descargan de las fuentes oficiales.

## ⚠️ Limitaciones

- Son **7 meses** de datos. Sirven para comparar regiones y marcas, **no** para afirmar tendencias de largo plazo ni relaciones de causa con variables macroeconómicas.
- Los precios provienen de una **encuesta por muestreo** de ANP, no de un censo de estaciones. Según la prensa, ANP ha recortado la cobertura de la encuesta en 2024 y 2025, por lo que las comparaciones entre periodos deben hacerse sobre las **mismas ciudades**.
- Los promedios son promedios simples de registros de precios, no ponderados por ventas.
- La relación etanol/gasolina no se muestra en estados con menos de 20 estaciones que venden etanol.
- El IPCA incluye los combustibles, así que compararlo con su precio es en parte circular.
- Las correlaciones se reportan como descripción, no como explicación.

## 🗺️ Próximos pasos

- [x] Carga, limpieza y verificación de los datos
- [x] Exploración y consultas SQL
- [x] Cruce con dólar, Selic e IPCA
- [x] Mapas por estado con control de muestra mínima
- [x] App interactiva en Streamlit (clic en un estado y ver su ficha de datos)
- [x] Modelo de machine learning (versión 1: regresión Ridge, ubicación vs. bandera)
- [ ] Capítulo de logística: diésel y costo de mover mercancía entre regiones
- [ ] Dashboard en Power BI y tablas en Excel
- [ ] Presentación del proyecto

---

👩‍💻 **Autora:** María Alejandra López · Analista de datos · [GitHub](https://github.com/alelopez9411-ux) · [LinkedIn](https://www.linkedin.com/in/maria-alejandra-lopez-datos)
