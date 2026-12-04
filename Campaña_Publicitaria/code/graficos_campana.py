import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Cargar datos
df = pd.read_csv('data/DATASET_PARA_GRAFICOS.csv')

# Filtrar las marcas desconocidas
df_marcas = df[(df['Marca'] != 'Desconocida') & (df['Marca'] != 'Desconocido')]

# Contar la frecuencia (popularidad) de cada marca
plt.figure(figsize=(12, 6))
marcas_frecuentes = df_marcas['Marca'].value_counts().head(10)

# Crear el gráfico
sns.barplot(x=marcas_frecuentes.values, y=marcas_frecuentes.index, palette='viridis')
plt.title('Marcas con Mayor Oferta y Rotación en el Mercado Cubano', fontsize=15)
plt.xlabel('Cantidad de Anuncios Publicados')
plt.ylabel('Marca')
plt.tight_layout()

# Guardar con un nombre nuevo para la campaña
plt.savefig('data/graficos/07_marcas_populares.png')
print("✅ Gráfico de popularidad guardado como 07_marcas_populares.png")
