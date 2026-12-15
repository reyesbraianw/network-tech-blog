# 2. Mostrar el menú y retornar la opción elegida.
def mostrar_menu():
    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Validar posts")
    print("5. Salir")

    try:
        return int(input("Seleccioná una opción: "))
    except ValueError:
        print("Error: ingresá un número.")
        return None


def pedir_titulo():
    return input("Buscar por titulo: ")


def pedir_tag():
    return input("Ingresá un tag: ")
