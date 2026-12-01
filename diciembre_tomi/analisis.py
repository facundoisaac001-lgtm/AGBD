import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

# 1. Configuración de la conexión a MariaDB de PAMILU (con puerto)
usuario = "pamilu"
password = "pam123456"
host = "10.9.120.5"
puerto = 3306
database = "PAMILU"

# Crear la conexión especificando el puerto en la URL
conexion_str = f"mysql+pymysql://{usuario}:{password}@{host}:{puerto}/{database}"
motor = create_engine(conexion_str)

# 2. Cargar los datos de la tabla 'productos' en un DataFrame de Pandas
query = "SELECT * FROM productos;"
df = pd.read_sql(query, motor)

# Mostrar los datos en la terminal para verificar
print("--- DATOS OBTENIDOS DE LA BASE DE DATOS ---")
print(df.head())

# 3. Generar y guardar el gráfico como imagen para la presentación
plt.figure(figsize=(10, 6))
plt.bar(df['nombre'], df['stock'], color='skyblue', edgecolor='black')

# Títulos y etiquetas del gráfico
plt.title('Stock Disponible por Producto - PAMILU', fontsize=14, fontweight='bold')
plt.xlabel('Productos', fontsize=12)
plt.ylabel('Stock (Unidades)', fontsize=12)
plt.xticks(rotation=45, ha='right')

# Ajustar diseño y guardar la imagen en la carpeta
plt.tight_layout()
plt.savefig('stock_productos.png')
print("\n¡Gráfico guardado exitosamente como 'stock_productos.png'!")