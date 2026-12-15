# Preentrega 5 - Braian Reyes - Network Tech Blog
from blog.datos import posts
from blog.menu import mostrar_menu, pedir_titulo, pedir_tag
from blog.operaciones import listar_posts, buscar_por_titulo, filtrar_por_tag
from blog.validaciones import validar_posts


if __name__ == "__main__":
    while True:
        opcion = mostrar_menu()
        if opcion == 1:
            listar_posts(posts)
        elif opcion == 2:
            buscar_por_titulo(posts, pedir_titulo())
        elif opcion == 3:
            filtrar_por_tag(posts, pedir_tag())
        elif opcion == 4:
            validar_posts(posts)
        elif opcion == 5:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break
        elif opcion is not None:
            print("Opción inválida, intenta de nuevo")
