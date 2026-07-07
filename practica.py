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
        if opcion == "1":
            print("\n--- REGISTRAR NUEVO ELEMENTO ---")
            nombre = input("Ingrese el nombre del artículo: ").strip()
            
            if nombre == "":
                print("❌ El nombre no puede quedar vacío.")
                continue
                
            # Manejo de excepciones para validar que el stock sea un número válido
            try:
                cantidad = int(input(f"Ingrese la cantidad para '{nombre}': "))
                
                # Guardamos los datos juntos como un diccionario pequeño dentro de nuestra lista
                articulo = {"nombre": nombre, "cantidad": cantidad}
                datos_negocio.append(articulo)
                
                print(f"✅ '{nombre}' registrado con éxito con {cantidad} unidades.")
                
            except ValueError:
                print("❌ Error crítico: La cantidad debe ser un número entero válido.")

# Llamamos a la función para que se ejecute el menú
menu_principal()