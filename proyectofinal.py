inventario = [  "empanada", "jugo", "papas", "galletas", "chocolatina",
    "gaseosa", "agua", "arepa", "yogurt", "gomitas",
    "chicle", "mani", "helado", "pizza", "pera",
    "banana", "cafe", "te", "torta", "dona"]

pedidos_pendientes = []

print("Holaaa, bienvenido ala tiendita sansimon ")

while True:
    print("\n--- MENU PRINCIPAL ---")
    print("1. Ver lo que tenemos disponible")
    print("2. hacer un nuevo pedido")
    print("3. Entregar todos los pedidos pendientes")
    print("4. Salir del sistema")

    opcion = input("Elige una opcion (1-4): ")

    if opcion == "1":
        print("\nHolaaa, esto es lo que tenemos en este momento:")
        for producto in inventario:
            print("-", producto)

    elif opcion == "2":
        estudiante = input("Escribe tu nombre: ").title()
        producto = input("Producto que desea: ").lower()

        if producto in inventario:
            pedido = estudiante + " - " + producto
            pedidos_pendientes.append(pedido)
            print("Pedido registrado correctamente.")
        else:
            print("No tenemos este producto:(")

    elif opcion == "3":
        if len(pedidos_pendientes) == 0:
            print("No hay pedidos pendientes.")
        else:
            print("\nEntregando pedidos:")
            for pedido in pedidos_pendientes:
                print("Entregando pedido a", pedido)

            pedidos_pendientes.clear()
            print("Todos los pedidos fueron entregados, que lo disfrutes!!")

    elif opcion == "4":
        print("Cerrando el sistema. ¡Chaooo que estes bien :)")
        break

    else:
        print("Opción no válida. Intentalo de nuevo.")