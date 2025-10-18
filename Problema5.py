import sqlite3
import csv
from datetime import datetime

def procesar_ventas_simple():
    """Versión simplificada del procesador de ventas"""
    
    # Conectar a SQLite
    conn_sqlite = sqlite3.connect("base.db")
    cursor_sqlite = conn_sqlite.cursor()
    
    # Procesar ventas
    ventas_procesadas = []
    totales_producto = {}
    
    with open("ventas.csv", "r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        
        for fila in lector:
            try:
                producto = fila["producto"]
                fecha = fila["fecha"]
                precio_usd = float(fila["precio"])
                cantidad = int(fila["cantidad"])
                
                # Obtener tipo de cambio
                cursor_sqlite.execute(
                    "SELECT compra, venta FROM sunat_info WHERE fecha = ?", 
                    (fecha,)
                )
                resultado = cursor_sqlite.fetchone()
                
                if resultado:
                    compra, venta = resultado
                    tipo_cambio = (compra + venta) / 2
                    
                    # Convertir a soles
                    precio_soles = precio_usd * tipo_cambio
                    total_soles = precio_soles * cantidad
                    
                    # Guardar venta procesada
                    venta_procesada = {
                        "producto": producto,
                        "fecha": fecha,
                        "precio_usd": precio_usd,
                        "precio_soles": round(precio_soles, 2),
                        "cantidad": cantidad,
                        "total_soles": round(total_soles, 2),
                        "tipo_cambio": round(tipo_cambio, 3)
                    }
                    ventas_procesadas.append(venta_procesada)
                    
                    # Acumular total por producto
                    if producto in totales_producto:
                        totales_producto[producto] += total_soles
                    else:
                        totales_producto[producto] = total_soles
                        
                    print(f"Procesado: {producto} - S/{precio_soles:.2f}")
                    
            except Exception as e:
                print(f"Error procesando {fila}: {e}")
                continue
    
    conn_sqlite.close()
    
    # Mostrar resultados
    print("\n" + "="*50)
    print("TOTALES POR PRODUCTO (SOLES):")
    print("="*50)
    for producto, total in totales_producto.items():
        print(f"{producto}: S/ {total:,.2f}")
    
    total_general = sum(totales_producto.values())
    print(f"\nTOTAL GENERAL: S/ {total_general:,.2f}")
    
    return ventas_procesadas, totales_producto

# Ejecutar versión simple
ventas, totales = procesar_ventas_simple()