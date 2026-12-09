from pathlib import Path
import zipfile

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
ZIP_PATH = BASE_DIR / 'Sample - Superstore.csv.zip'
CSV_NAME = 'Sample - Superstore.csv'

# 1. Cargar los datos desde el archivo ZIP
with zipfile.ZipFile(ZIP_PATH, 'r') as zip_file:
    with zip_file.open(CSV_NAME) as csv_file:
        df = pd.read_csv(csv_file, encoding='latin-1')

print("--- Primeras filas del dataset original ---")
print(df.head())
print(f"\nEl dataset tiene {df.shape[0]} filas y {df.shape[1]} columnas")

# 2. Convertir fechas (Power BI necesita fechas reales, no texto)
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%m/%d/%Y')
df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%m/%d/%Y')

# 3. Feature Engineering para el Dashboard
# Crear columna de Año y Mes
df['Año'] = df['Order Date'].dt.year
df['Mes'] = df['Order Date'].dt.month
df['Mes_Nombre'] = df['Order Date'].dt.strftime('%B')

# Calcular el Margen de Ganancia (Profit / Sales)
# Evitamos dividir por cero
df['Margen_Ganancia'] = df['Profit'].div(df['Sales']).where(df['Sales'] != 0, 0) * 100

# 4. Seleccionar solo las columnas que nos importan para el Dashboard
columnas_finales = [
    'Order ID', 'Order Date', 'Ship Date', 'Ship Mode', 'Customer Name', 
    'Segment', 'Country', 'City', 'State', 'Region', 'Category', 
    'Sub-Category', 'Sales', 'Quantity', 'Discount', 'Profit', 
    'Año', 'Mes', 'Mes_Nombre', 'Margen_Ganancia'
]

df_limpio = df[columnas_finales].copy()

# 5. Guardar el archivo final para Power BI
output_path = BASE_DIR / 'datos_ventas_powerbi.csv'
df_limpio.to_csv(output_path, index=False)

print("\n¡Archivo 'datos_ventas_powerbi.csv' creado con éxito!")
print("Este archivo está listo para ser cargado en Power BI.")