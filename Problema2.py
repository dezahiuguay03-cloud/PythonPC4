#Usar clases, funciones, y un menu para organizar el programa

#1. Pedir un nro. entero entre 1 y 10, guardar en un fichero con el nombre tabla-n.txt, su tabla de multiplicar, donde n es el nro introducido

import os

def guardar_tabla_multiplicar():
    """Solicita un número y guarda su tabla de multiplicar en un archivo"""
    try:
        numero = int(input("Ingrese un número entre 1 y 10: "))
        
        if numero < 1 or numero > 10:
            print("Error: El número debe estar entre 1 y 10")
            return
        
        nombre_archivo = f"tabla-{numero}.txt"
        
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
            archivo.write(f"Tabla de multiplicar del {numero}\n")
            archivo.write("=" * 25 + "\n")
            for i in range(1, 13):
                resultado = numero * i
                archivo.write(f"{numero} x {i} = {resultado}\n")
        
        print(f"Tabla del {numero} guardada en {nombre_archivo}")
        
    except ValueError:
        print("Error: Debe ingresar un número entero válido")
    except Exception as e:
        print(f"Error inesperado: {e}")

def leer_tabla_completa():
    """Lee y muestra toda la tabla de multiplicar de un número"""
    try:
        numero = int(input("Ingrese un número entre 1 y 10: "))
        
        if numero < 1 or numero > 10:
            print("Error: El número debe estar entre 1 y 10")
            return
        
        nombre_archivo = f"tabla-{numero}.txt"
        
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            contenido = archivo.read()
            print(f"\nTabla de multiplicar del {numero}:")
            print(contenido)
            
    except FileNotFoundError:
        print(f"Error: No existe el archivo tabla-{numero}.txt")
        print("Primero debe generar la tabla usando la opción 1")
    except ValueError:
        print("Error: Debe ingresar un número entero válido")
    except Exception as e:
        print(f"Error inesperado: {e}")

def leer_linea_tabla():
    """Lee y muestra una línea específica de la tabla de multiplicar"""
    try:
        n = int(input("Ingrese el número de la tabla (n) entre 1 y 10: "))
        m = int(input("Ingrese el número de línea (m) entre 1 y 10: "))
        
        if n < 1 or n > 10 or m < 1 or m > 10:
            print("Error: Ambos números deben estar entre 1 y 10")
            return
        
        nombre_archivo = f"tabla-{n}.txt"
        
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            lineas = archivo.readlines()
            
            # Las líneas 0 y 1 son el encabezado, las operaciones empiezan en línea 2
            if len(lineas) >= m + 2:  # +2 por el encabezado (línea 0 y 1)
                linea_solicitada = lineas[m + 1].strip()  # +1 porque lineas[0] y lineas[1] son encabezados
                print(f"\nLínea {m} de la tabla del {n}: {linea_solicitada}")
            else:
                print("Error: La línea solicitada no existe en el archivo")
                
    except FileNotFoundError:
        print(f"Error: No existe el archivo tabla-{n}.txt")
        print("Primero debe generar la tabla usando la opción 1")
    except ValueError:
        print("Error: Debe ingresar números enteros válidos")
    except Exception as e:
        print(f"Error inesperado: {e}")

def mostrar_archivos_tablas():
    """Muestra los archivos de tablas existentes"""
    archivos_tablas = [archivo for archivo in os.listdir() if archivo.startswith('tabla-') and archivo.endswith('.txt')]
    
    if archivos_tablas:
        print("\nArchivos de tablas existentes:")
        for archivo in archivos_tablas:
            print(f"  - {archivo}")
    else:
        print("\nNo hay archivos de tablas generados aún")

def menu():
    """Muestra el menú principal"""
    while True:
        print("\n" + "=" * 50)
        print("          GESTOR DE TABLAS DE MULTIPLICAR")
        print("=" * 50)
        print("1. Guardar tabla de multiplicar")
        print("2. Leer tabla completa")
        print("3. Leer línea específica de tabla")
        print("4. Mostrar archivos existentes")
        print("5. Salir")
        print("=" * 50)
        
        opcion = input("Seleccione una opción (1-5): ").strip()
        
        if opcion == '1':
            guardar_tabla_multiplicar()
        elif opcion == '2':
            leer_tabla_completa()
        elif opcion == '3':
            leer_linea_tabla()
        elif opcion == '4':
            mostrar_archivos_tablas()
        elif opcion == '5':
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida. Por favor, seleccione 1-5")

# Versión alternativa sin menú (más simple)
def version_simple():
    """Versión simple sin menú para testing rápido"""
    print("=== VERSIÓN SIMPLE ===")
    
    # Ejemplo de guardar tabla
    numero = 5
    nombre_archivo = f"tabla-{numero}.txt"
    
    with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
        for i in range(1, 13):
            archivo.write(f"{numero} x {i} = {numero * i}\n")
    
    print(f"Tabla del {numero} guardada en {nombre_archivo}")
    
    # Ejemplo de leer línea específica
    n, m = 5, 3
    try:
        with open(f"tabla-{n}.txt", 'r', encoding='utf-8') as archivo:
            lineas = archivo.readlines()
            if len(lineas) >= m:
                print(f"Línea {m}: {lineas[m-1].strip()}")
    except FileNotFoundError:
        print(f"Archivo tabla-{n}.txt no encontrado")

if __name__ == "__main__":
    # Ejecutar el menú principal
    menu()
    
    # Para usar la versión simple, descomenta la siguiente línea:
    # version_simple()