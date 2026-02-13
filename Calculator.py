def calculadora():
    print("=== Calculadora Básica ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    opcion = input("Elige una opción (1-4): ")

    if opcion not in ("1", "2", "3", "4"):
        print("❌ Opción no válida")
        return

    try:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
    except ValueError:
        print("❌ Debes ingresar números válidos")
        return

    if opcion == "1":
        resultado = num1 + num2
        operacion = "Suma"
    elif opcion == "2":
        resultado = num1 - num2
        operacion = "Resta"
    elif opcion == "3":
        resultado = num1 * num2
        operacion = "Multiplicación"
    elif opcion == "4":
        if num2 == 0:
            print("No se puede dividir entre cero")
            return
        resultado = num1 / num2
        operacion = "División"

    print(f"✅ {operacion}: {resultado}")


# Ejecutar la calculadora
calculadora()