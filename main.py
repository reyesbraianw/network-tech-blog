
# Network Tech Blog - Preentrega 6
# Braian Reyes

from blog.modelos import Blog
from blog.datos import cargar_posts, guardar_posts
from blog.menu import mostrar_menu, pedir_titulo, pedir_tag, crear_post
from blog.operaciones import mostrar_posts


def main():
    blog = Blog()

    for post in cargar_posts():
        blog.agregar_post(post)

    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            mostrar_posts(blog.listar_posts())

        elif opcion == 2:
            titulo = pedir_titulo()

            if titulo:
                mostrar_posts(blog.buscar_por_titulo(titulo))
            else:
                print("Ingresa un termino de busqueda.")

        elif opcion == 3:
            tag = pedir_tag()

            if tag:
                mostrar_posts(blog.filtrar_por_tag(tag))
            else:
                print("Ingresa una etiqueta.")

        elif opcion == 4:
            crear_post(blog)

        elif opcion == 5:
            blog.validar_posts()

        elif opcion == 6:
            guardar_posts(blog.listar_posts())

        elif opcion == 7:
            print("Gracias por usar el blog. Hasta luego!")
            break

        elif opcion is not None:
            print("Opcion invalida, intenta de nuevo.")


if __name__ == "__main__":
    main()
