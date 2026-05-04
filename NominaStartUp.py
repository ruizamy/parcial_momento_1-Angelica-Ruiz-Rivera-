def ejecutar_sistema():
    # Constantes basadas en las reglas de negocio
    SALARIO_MINIMO_X2 = 2600000
    AUXILIO_TRANSPORTE = 160000
    DESCUENTO_LEY = 0.08  # 4% Salud + 4% Pensión
    
    empleados = []

    while True:
        print("\n--- SISTEMA DE GESTIÓN DE NÓMINA ---")
        print("1. Registrar Empleado")
        print("2. Calcular Nómina")
        print("3. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del empleado: ")
            try:
                salario_base = float(input("Salario base: "))
                dias_trabajados = int(input("Días trabajados (1-30): "))
                
                # Guardamos la información en un diccionario
                empleado = {
                    "nombre": nombre,
                    "salario_base": salario_base,
                    "dias_trabajados": dias_trabajados
                }
                empleados.append(empleado)
                print(f"¡Empleado {nombre} registrado con éxito!")
            except ValueError:
                print("Error: El salario y los días deben ser valores numéricos.")