# 📊 Dashboard de Ventas y KPIs - Superstore

## 1. 🎯 Objetivo
Transformar datos transaccionales crudos en un Dashboard interactivo (Business Intelligence) que permita a la gerencia de una tienda minorista monitorear el desempeño de las ventas, la rentabilidad y la evolución geográfica del negocio.

## 2. 📊 Dataset
* **Fuente:** Kaggle - "Superstore Dataset".
* **Tamaño:** Más de 9,900 registros de pedidos con fechas, categorías, regiones, ventas y ganancias.

## 3. ❓ Preguntas y Respuestas (Hallazgos)
* **¿Cuál es el ingreso total y la ganancia acumulada de la empresa?**
  * **Respuesta:** El dashboard revela ventas totales por **$2,297,200.86** (más de 2.2 millones) y una ganancia acumulada de **$286,397.02**.
* **¿Cómo han evolucionado las ventas a lo largo de los años (tendencia)?**
  * **Respuesta:** Las ventas muestran una tendencia de **crecimiento exponencial y constante** desde 2014 hasta 2017, lo que indica una excelente salud financiera.
* **¿En qué estados se concentra la mayor cantidad de ingresos?**
  * **Respuesta:** El mapa geográfico muestra que los estados de **California** y **Nueva York** concentran la mayor cantidad de ingresos (burbujas más grandes).
* **¿Cómo se comportan las ventas si filtramos por región (Este, Oeste, Central, Sur)?**
  * **Respuesta:** El Dashboard permite interactividad. Al filtrar, se observa que la región **West (Oeste)** es la más rentable, seguida de East (Este). Las regiones Central y South tienen un volumen considerable pero márgenes más ajustados.

## 4. 🧹 Limpieza de Datos
* **ETL en Python (Pandas):** Conversión de la columna de fechas a formato `datetime`.
* Extracción de columnas `Año` y `Mes` para facilitar el análisis temporal.
* Cálculo del margen de ganancia (`Margen_Ganancia`) a partir de las columnas de Ventas y Ganancias.

## 5. 📈 Visualizaciones (Power BI)
* **Tarjetas KPI:** Total de Ventas y Ganancia Total.
* **Gráfico de Líneas:** Evolución de ventas por año (2014-2017).
* **Mapa Geográfico:** Distribución de ventas por estado en EE.UU.
* **Segmentador:** Filtro dinámico por Región.

## 6. 🤖 Machine Learning
*No aplica.* Este es un proyecto puro de Business Intelligence y Visualización de Datos. El valor reside en la limpieza en Python y la narrativa visual en Power BI.

## 7. 📊 Resultados
* Se identificó una tendencia de crecimiento constante y positiva en las ventas desde el año 2014 hasta el 2017.
* El estado de California representa el mayor volumen de ventas, seguido por Nueva York.
* El Dashboard permite a los directivos identificar de inmediato que la región "West" (Oeste) es la que más ingresos genera.

## 8. 🏁 Conclusiones
La visualización de datos es la herramienta más poderosa para la toma de decisiones ejecutivas. Un Dashboard bien diseñado no solo muestra números, sino que cuenta una historia. En este caso, la empresa está en una trayectoria de crecimiento sólido, pero debe enfocar sus esfuerzos de marketing en los estados con mayor retorno de inversión (California y Nueva York).

## 9. 🚀 Próximos Pasos
* Agregar gráficos de rentabilidad por categoría de producto (Tecnología vs. Muebles).
* Conectar el Dashboard a una base de datos en vivo (SQL Server) para que se actualice automáticamente.

## 10. 📸 Capturas de Pantalla
*Vista previa del Dashboard interactivo:*
![Dashboard de Ventas](Dashboard_Ventas_Superstore.png)
*(Nota: Asegúrate de exportar una imagen de tu dashboard de Power BI y nombrarla así en la carpeta del proyecto).*
