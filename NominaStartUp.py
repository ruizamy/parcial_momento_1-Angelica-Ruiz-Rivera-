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
                
        elif opcion == "2":
            if not empleados:
                print("No hay empleados registrados.")
                continue

            print("\n--- RESUMEN DE PAGOS ---")
            for emp in empleados:
                # Cálculo proporcional a días trabajados
                pago_proporcional = (emp["salario_base"] / 30) * emp["dias_trabajados"]
                
                # Aplicación de regla de Auxilio de Transporte
                # Se calcula sobre el salario base según la norma
                transporte = AUXILIO_TRANSPORTE if emp["salario_base"] < SALARIO_MINIMO_X2 else 0
                if transporte > 0:
                    transporte = (transporte / 30) * emp["dias_trabajados"]

                # Deducciones (Salud y Pensión sobre el pago proporcional)
                deducciones = pago_proporcional * DESCUENTO_LEY
                
                total_pagar = pago_proporcional + transporte - deducciones

                print(f"Empleado: {emp['nombre']}")
                print(f"  > Sueldo Devengado: ${pago_proporcional:,.0f}")
                print(f"  > Auxilio Transporte: ${transporte:,.0f}")
                print(f"  > Deducciones (8%): ${deducciones:,.0f}")
                print(f"  > TOTAL NETO: ${total_pagar:,.0f}")
                print("-" * 25)

        elif opcion == "3":
            print("Saliendo del sistema... ¡Buen día!")
            break
        
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    ejecutar_sistema()
    