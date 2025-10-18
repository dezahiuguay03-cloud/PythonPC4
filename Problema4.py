import requests
import sqlite3
from datetime import datetime, timedelta
import time

# Configuración
API_URL = "https://api.apis.net.pe/v1/tipo-cambio-sunat"
DB_NAME = "base.db"

def procesar_sunat_2023():
    """Versión ultra-simplificada del ejercicio"""
    print("Iniciando proceso SUNAT 2023...")
    
    # Crear base de datos
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sunat_info (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            compra REAL NOT NULL,
            venta REAL NOT NULL,
            origen TEXT NOT NULL,
            moneda TEXT NOT NULL
        )
    ''')
    conn.commit()
    
    # Obtener datos
    datos_insertados = 0
    fecha = datetime(2023, 1, 1)
    
    while fecha.year == 2023:
        if fecha.weekday() < 5:  # Lunes a Viernes
            fecha_str = fecha.strftime("%Y-%m-%d")
            
            try:
                response = requests.get(f"{API_URL}?fecha={fecha_str}")
                if response.status_code == 200:
                    datos = response.json()
                    
                    # Insertar en base de datos
                    cursor.execute('''
                        INSERT INTO sunat_info (fecha, compra, venta, origen, moneda)
                        VALUES (?, ?, ?, ?, ?)
                    ''', (fecha_str, datos['compra'], datos['venta'], datos['origen'], datos['moneda']))
                    
                    datos_insertados += 1
                    print(f"✓ {fecha_str}: Compra {datos['compra']} | Venta {datos['venta']}")
                
            except Exception as e:
                print(f"✗ {fecha_str}: Error - {e}")
            
            time.sleep(0.1)
        
        fecha += timedelta(days=1)
    
    conn.commit()
    
    # Mostrar resultados
    print(f"\nRESUMEN:")
    print(f"Registros insertados: {datos_insertados}")
    
    # Mostrar últimos 10 registros
    cursor.execute('''
        SELECT fecha, compra, venta FROM sunat_info 
        ORDER BY fecha DESC LIMIT 10
    ''')
    
    print("\nÚLTIMOS 10 REGISTROS:")
    for fila in cursor.fetchall():
        print(f"  {fila[0]}: Compra {fila[1]} | Venta {fila[2]}")
    
    conn.close()
    print(f"\nProceso completado. Base de datos: {DB_NAME}")

# Ejecutar directamente
if __name__ == "__main__":
    procesar_sunat_2023()