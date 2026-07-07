# Lista vacía que simulará nuestra base de datos para guardar registros
datos_negocio = []

def menu_principal():
    while True:
        print("\n=== MENÚ EVALUACIÓN ===")
        print("1. Registrar Datos")
        print("2. Mostrar Registros")
        print("3. Salir del Programa")
        
        opcion = input("Seleccione una opción (1-3): ")
        
        if opcion == "1":
            print("-> Aquí irá la lógica para registrar.")
        elif opcion == "2":
            print("-> Aquí irá la lógica para mostrar.")
        elif opcion == "3":
            print("👋 Saliendo del sistema. ¡Mucho éxito!")
            break  # Rompe el bucle para terminar el programa
        else:
            print("❌ Opción inválida. Intente nuevamente.")

# Llamamos a la función para que se ejecute el menú
menu_principal()