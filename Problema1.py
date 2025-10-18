import requests
from urllib.parse import urljoin

def descargar_archivo(url, nombre_local):
    """Descarga el archivo desde GitHub"""
    try:
        response = requests.get(url)
        response.raise_for_status()  # Lanza excepción si hay error HTTP
        
        with open(nombre_local, 'w', encoding='utf-8') as archivo:
            archivo.write(response.text)
        
        print(f"Archivo descargado exitosamente como: {nombre_local}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"Error al descargar el archivo: {e}")
        return False

def procesar_temperaturas(nombre_archivo):
    """Procesa el archivo de temperaturas y calcula estadísticas"""
    try:
        fechas = []
        temperaturas = []
        
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            for numero_linea, linea in enumerate(archivo, 1):
                linea = linea.strip()
                
                # Saltar líneas vacías
                if not linea:
                    continue
                
                # Dividir la línea por la coma
                partes = linea.split(',')
                
                # Validar formato
                if len(partes) != 2:
                    print(f"Advertencia: Formato inválido en línea {numero_linea}: {linea}")
                    continue
                
                fecha, temp_str = partes
                
                # Convertir temperatura a float
                try:
                    temperatura = float(temp_str)
                    fechas.append(fecha)
                    temperaturas.append(temperatura)
                except ValueError:
                    print(f"Advertencia: Temperatura inválida en línea {numero_linea}: {temp_str}")
                    continue
        
        # Verificar si hay datos
        if not temperaturas:
            print("No se encontraron datos válidos en el archivo.")
            return None
        
        # Calcular estadísticas
        temp_promedio = sum(temperaturas) / len(temperaturas)
        temp_maxima = max(temperaturas)
        temp_minima = min(temperaturas)
        
        # Encontrar las fechas correspondientes a max y min
        fecha_maxima = fechas[temperaturas.index(temp_maxima)]
        fecha_minima = fechas[temperaturas.index(temp_minima)]
        
        return {
            'total_registros': len(temperaturas),
            'promedio': temp_promedio,
            'maxima': temp_maxima,
            'minima': temp_minima,
            'fecha_maxima': fecha_maxima,
            'fecha_minima': fecha_minima,
            'rango': temp_maxima - temp_minima
        }
        
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {nombre_archivo}")
        return None
    except Exception as e:
        print(f"Error inesperado al procesar el archivo: {e}")
        return None

def guardar_resumen(estadisticas, nombre_archivo_salida):
    """Guarda las estadísticas en un archivo de resumen"""
    try:
        with open(nombre_archivo_salida, 'w', encoding='utf-8') as archivo:
            archivo.write("RESUMEN DE TEMPERATURAS\n")
            archivo.write("=" * 30 + "\n\n")
            archivo.write(f"Total de registros procesados: {estadisticas['total_registros']}\n")
            archivo.write(f"Temperatura promedio: {estadisticas['promedio']:.2f}°C\n")
            archivo.write(f"Temperatura máxima: {estadisticas['maxima']:.2f}°C (Fecha: {estadisticas['fecha_maxima']})\n")
            archivo.write(f"Temperatura mínima: {estadisticas['minima']:.2f}°C (Fecha: {estadisticas['fecha_minima']})\n")
            archivo.write(f"Rango de temperaturas: {estadisticas['rango']:.2f}°C\n")
        
        print(f"Resumen guardado exitosamente en: {nombre_archivo_salida}")
        return True
        
    except Exception as e:
        print(f"Error al guardar el resumen: {e}")
        return False

def main():
    # Configuración
    url_github = "https://raw.githubusercontent.com/gdelgador/ProgramacionPython202508/main/Modulo4/src/temperaturas.txt"
    archivo_entrada = "temperaturas.txt"
    archivo_salida = "resumen_temperaturas.txt"
    
    print("=== PROCESADOR DE TEMPERATURAS ===\n")
    
    # Paso 1: Descargar el archivo
    print("1. Descargando archivo...")
    if not descargar_archivo(url_github, archivo_entrada):
        return
    
    # Paso 2: Procesar temperaturas
    print("2. Procesando datos...")
    estadisticas = procesar_temperaturas(archivo_entrada)
    
    if estadisticas is None:
        return
    
    # Paso 3: Guardar resumen
    print("3. Generando resumen...")
    if guardar_resumen(estadisticas, archivo_salida):
        # Mostrar resultados en pantalla también
        print("\n" + "=" * 50)
        print("RESULTADOS OBTENIDOS:")
        print(f"• Temperatura promedio: {estadisticas['promedio']:.2f}°C")
        print(f"• Temperatura máxima: {estadisticas['maxima']:.2f}°C ({estadisticas['fecha_maxima']})")
        print(f"• Temperatura mínima: {estadisticas['minima']:.2f}°C ({estadisticas['fecha_minima']})")
        print("=" * 50)

if __name__ == "__main__":
    main()