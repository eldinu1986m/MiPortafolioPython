import pandas as pd

# Datos ficticios de biofertilizantes
datos_suelo = {
    'Muestra': ['M1', 'M2', 'M3'],
    'pH': [6.5, 7.0, 6.8],
    'Nutrientes': [80, 90, 85],  # Nivel de nutrientes
    'Eficiencia': [75, 85, 80]   # % de regeneración
}

df_suelo = pd.DataFrame(datos_suelo)
print("Análisis de Datos de Suelo:")
print(df_suelo.describe())  # Estadísticas básicas

# Recomendación simple
if df_suelo['pH'].mean() < 7:
    print("Recomendación: Añadir lixiviados para balancear pH.")