import pandas as pd
import matplotlib.pyplot as plt

# Datos ficticios de un embudo de ventas (puedes reemplazar con datos reales de un CSV)
datos = {
    'Etapa': ['Leads', 'Oportunidades', 'Propuestas', 'Cierres'],
    'Cantidad': [1000, 600, 300, 150],  # Ejemplo: conversión descendente
    'Tasa_Conversion': [0, 60, 50, 50]  # Porcentajes de conversión por etapa
}

# Crear un DataFrame con pandas para manejar los datos
df = pd.DataFrame(datos)

# Calcular métricas: por ejemplo, valor total asumiendo un valor por cierre
value_per_close = 1000
df['Valor_Estimado'] = 0
df.loc[df['Etapa'] == 'Cierres', 'Valor_Estimado'] = df['Cantidad'] * value_per_close

# Calcular la tasa de conversión por etapa (respecto a la etapa anterior)
df['Tasa_Conversion'] = df['Cantidad'].div(df['Cantidad'].shift(1)) * 100
df['Tasa_Conversion'].iloc[0] = 0  # primera etapa no tiene etapa anterior

# Imprimir resumen
print("Resumen del Embudo de Ventas:")
print(df)

# Visualización: Gráfico de embudo
plt.figure(figsize=(8, 6))
plt.barh(df['Etapa'], df['Cantidad'], color='skyblue')
plt.xlabel('Cantidad')
plt.title('Embudo de Ventas')
plt.gca().invert_yaxis()  # Para que el embudo vaya de arriba a abajo

# Guardar la figura para uso en entornos no interactivos
plt.savefig('embudo_ventas.png', bbox_inches='tight')
plt.show()

# Análisis simple: Tasa de conversión total
conversion_total = (df['Cantidad'].iloc[-1] / df['Cantidad'].iloc[0]) * 100
print(f"Tasa de conversión total: {conversion_total:.2f}%")