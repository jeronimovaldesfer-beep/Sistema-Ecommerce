# Sistema de gestion de pedidos E-commerce
# Autor: Jeronimo Valdes

pedidos = []


def mostrar_menu():
    print("\n====================================")
    print("       LUSSO WEAR - ECOMMERCE")
    print("====================================")
    print("1. Registrar pedido")
    print("2. Consultar pedidos")
    print("3. Consultar ventas y ganancias")
    print("4. Salir")
    print("====================================")


def registrar_pedido():
    print("\n--- REGISTRAR PEDIDO ---")

    cliente = input("Nombre del cliente: ").strip()
    producto = input("Nombre del producto: ").strip()

    if not cliente or not producto:
        print("Debe completar todos los campos.")
        return

    try:
        cantidad = int(input("Cantidad de unidades: "))
        precio = int(input("Precio de venta por unidad: "))
        costo = int(input("Costo por unidad: "))
        envio = int(input("Costo total del envio: "))

        if cantidad <= 0 or precio <= 0 or costo < 0 or envio < 0:
            print("Los valores ingresados no son validos.")
            return

        total = cantidad * precio

        pedido = {
            "cliente": cliente,
            "producto": producto,
            "cantidad": cantidad,
            "precio": precio,
            "costo": costo,
            "envio": envio,
            "total": total
        }

        pedidos.append(pedido)

        print("\nPedido registrado exitosamente.")
        print(f"Total del pedido: ${total:,}")

    except ValueError:
        print("Error: ingrese valores numericos enteros.")


def consultar_pedidos():
    print("\n--- PEDIDOS REGISTRADOS ---")

    if not pedidos:
        print("No hay pedidos registrados.")
        return

    for numero, pedido in enumerate(pedidos, start=1):
        print("\n--------------------------------")
        print(f"Pedido numero: {numero}")
        print(f"Cliente: {pedido['cliente']}")
        print(f"Producto: {pedido['producto']}")
        print(f"Cantidad: {pedido['cantidad']}")
        print(f"Precio unitario: ${pedido['precio']:,}")
        print(f"Costo unitario: ${pedido['costo']:,}")
        print(f"Envio: ${pedido['envio']:,}")
        print(f"Total: ${pedido['total']:,}")
        print("--------------------------------")


def main():
    while True:
        mostrar_menu()

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            registrar_pedido()

        elif opcion == "2":
            consultar_pedidos()

        elif opcion == "3":
            print("Consulta de ganancias en desarrollo.")

        elif opcion == "4":
            print("Gracias por utilizar el sistema.")
            break

        else:
            print("Opcion invalida. Intente nuevamente.")


if __name__ == "__main__":
    main()