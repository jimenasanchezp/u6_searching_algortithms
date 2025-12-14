import time
# IMPORTAMOS LAS FUNCIONES Y CLASES DE LOS OTROS ARCHIVOS
from busqueda_lineal import busqueda_lineal
from busqueda_binaria import busqueda_binaria
from arbol_binario import ArbolBinario

def main():
    # Datos de prueba
    data_set = [15, 3, 9, 8, 20, 7, 2, 50, 12, 35]
    sorted_set = sorted(data_set) # Copia ordenada para binaria

    # Construimos el árbol
    arbol = ArbolBinario()
    for item in data_set:
        arbol.insertar(item)

    while True:
        print("\n" + "="*40)
        print("=== MENÚ MODULAR (ARCHIVOS SEPARADOS) ===")
        print(f"Datos: {data_set}")
        print("-" * 40)
        print("1. Búsqueda Lineal")
        print("2. Búsqueda Binaria")
        print("3. Búsqueda en Árbol Binario")
        print("4. Salir")
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == '4':
            break
        
        try:
            objetivo = int(input("Ingrese el número a buscar: "))
        except ValueError:
            continue

        inicio = time.perf_counter_ns()
        mensaje = ""

        if opcion == '1':
            idx = busqueda_lineal(data_set, objetivo)
            mensaje = f"Encontrado en índice: {idx}" if idx != -1 else "No encontrado."

        elif opcion == '2':
            idx = busqueda_binaria(sorted_set, objetivo)
            mensaje = f"Encontrado en índice ordenado: {idx}" if idx != -1 else "No encontrado."

        elif opcion == '3':
            nodo = arbol.buscar(objetivo)
            mensaje = f"Elemento {nodo.key} encontrado en Árbol." if nodo else "No encontrado en Árbol."
        
        else:
            print("Opción no válida.")
            continue

        fin = time.perf_counter_ns()
        print(f"Resultado: {mensaje}")
        print(f"Tiempo: {fin - inicio} ns")
        input("Enter para continuar...")

if __name__ == "__main__":
    main()