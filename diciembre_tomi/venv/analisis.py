import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

# 1. Conexión a la base de datos
usuario = "pamilu"
password = "pam123456"
host = "10.9.120.5"
puerto = 3306
database = "PAMILU"

conexion_str = f"mysql+pymysql://{usuario}:{password}@{host}:{puerto}/{database}"
motor = create_engine(conexion_str)

# 2. Cargar datos en Pandas
query = "SELECT * FROM productos;"
df = pd.read_sql(query, motor)

print("--- DATOS OBTENIDOS DE LA BASE DE DATOS ---")
print(df.head())

# 3. Generar y guardar el gráfico como imagen
plt.figure(figsize=(10, 6))
plt.bar(df['nombre'], df['stock'], color='skyblue', edgecolor='black')

plt.title('Stock Disponible por Producto - PAMILU', fontsize=14, fontweight='bold')
plt.xlabel('Productos', fontsize=12)
plt.ylabel('Stock (Unidades)', fontsize=12)
plt.xticks(rotation=45, ha='right')

plt.tight_layout()

# Guardar la imagen en la carpeta del proyecto
plt.savefig('stock_productos.png')
print("\n¡Gráfico creado y guardado con éxito como 'stock_productos.png'!")