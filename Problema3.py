def contar_lineas_codigo(ruta_archivo):
    """
    Cuenta las líneas de código válidas en un archivo .py
    Excluye líneas en blanco y comentarios
    """
    try:
        # Verificar que el archivo sea .py
        if not ruta_archivo.endswith('.py'):
            print("Error: El archivo debe tener extensión .py")
            return None
        
        # Contadores
        total_lineas = 0
        lineas_codigo = 0
        lineas_comentarios = 0
        lineas_blanco = 0
        
        print(f"Procesando archivo: {ruta_archivo}")
        print("-" * 40)
        
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            lineas = archivo.readlines()
            
            for numero_linea, linea in enumerate(lineas, 1):
                total_lineas += 1
                linea_limpia = linea.strip()
                
                # Línea en blanco
                if not linea_limpia:
                    lineas_blanco += 1
                    print(f"Línea {numero_linea}: [BLANCO]")
                
                # Comentario
                elif linea_limpia.startswith('#'):
                    lineas_comentarios += 1
                    print(f"Línea {numero_linea}: [COMENTARIO] {linea_limpia[:50]}{'...' if len(linea_limpia) > 50 else ''}")
                
                # Línea de código válida
                else:
                    lineas_codigo += 1
                    print(f"Línea {numero_linea}: [CÓDIGO] {linea_limpia[:50]}{'...' if len(linea_limpia) > 50 else ''}")
        
        # Mostrar resumen
        print("-" * 40)
        print("RESUMEN:")
        print(f"Total de líneas en archivo: {total_lineas}")
        print(f"Líneas de código válidas: {lineas_codigo}")
        print(f"Líneas de comentarios: {lineas_comentarios}")
        print(f"Líneas en blanco: {lineas_blanco}")
        print("-" * 40)
        
        return lineas_codigo
        
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{ruta_archivo}'")
        return None
    except PermissionError:
        print(f"Error: No tienes permisos para leer el archivo '{ruta_archivo}'")
        return None
    except UnicodeDecodeError:
        print(f"Error: Problema de codificación al leer el archivo '{ruta_archivo}'")
        return None
    except Exception as e:
        print(f"Error inesperado: {e}")
        return None

def main():
    """Función principal con interfaz de usuario"""
    print("=" * 50)
    print("    CONTADOR DE LÍNEAS DE CÓDIGO PYTHON")
    print("=" * 50)
    
    while True:
        print("\nOpciones:")
        print("1. Analizar un archivo .py")
        print("2. Salir")
        
        opcion = input("\nSeleccione una opción (1-2): ").strip()
        
        if opcion == '1':
            ruta = input("Ingrese la ruta del archivo .py: ").strip()
            
            # Si el usuario ingresa comillas, las removemos
            ruta = ruta.strip('"\'')
            
            if ruta:
                resultado = contar_lineas_codigo(ruta)
                if resultado is not None:
                    print(f"\n✅ El archivo tiene {resultado} líneas de código válidas")
                else:
                    print("\n❌ No se pudo contar las líneas de código")
            else:
                print("Error: Debe ingresar una ruta válida")
        
        elif opcion == '2':
            print("¡Hasta luego!")
            break
        
        else:
            print("Opción inválida. Por favor seleccione 1 o 2")

# Versión simple sin menú
def version_simple():
    """Versión simple para uso rápido"""
    ruta_archivo = input("Ingrese la ruta del archivo .py: ").strip()
    ruta_archivo = ruta_archivo.strip('"\'')
    
    resultado = contar_lineas_codigo(ruta_archivo)
    if resultado is not None:
        print(f"Líneas de código: {resultado}")
    else:
        print("No se pudo procesar el archivo")

# Función optimizada sin output detallado
def contar_loc_simple(ruta_archivo):
    """
    Versión minimalista que solo retorna el número de líneas de código
    """
    try:
        if not ruta_archivo.endswith('.py'):
            return None
            
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            lineas = archivo.readlines()
            
        lineas_codigo = 0
        for linea in lineas:
            linea_limpia = linea.strip()
            if linea_limpia and not linea_limpia.startswith('#'):
                lineas_codigo += 1
                
        return lineas_codigo
        
    except FileNotFoundError:
        return None
    except Exception:
        return None

if __name__ == "__main__":
    # Ejecutar programa completo con menú
    main()
    