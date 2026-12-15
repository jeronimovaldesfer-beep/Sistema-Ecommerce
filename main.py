# Sistema de gestion de pedidos E-commerce
# Autor: Jeronimo Valdes


def mostrar_menu():
    print("\n====================================")
    print("       LUSSO WEAR - ECOMMERCE")
    print("====================================")
    print("1. Registrar pedido")
    print("2. Consultar pedidos")
    print("3. Consultar ventas y ganancias")
    print("4. Salir")
    print("====================================")


def main():
    while True:
        mostrar_menu()

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            print("Registro de pedidos en desarrollo.")

        elif opcion == "2":
            print("Consulta de pedidos en desarrollo.")

        elif opcion == "3":
            print("Consulta de ganancias en desarrollo.")

        elif opcion == "4":
            print("Gracias por utilizar el sistema.")
            break

        else:
            print("Opcion invalida. Intente nuevamente.")


if __name__ == "__main__":
    main()