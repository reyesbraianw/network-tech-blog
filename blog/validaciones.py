
from blog.modelos import Autor, Post

estados_post = ("borrador", "publicado", "archivado")


def validar_post(post):
    errores = []

    if not isinstance(post, Post):
        errores.append("El post debe ser un objeto Post")
        return errores

    if type(post.id) != int or post.id <= 0:
        errores.append("El ID debe ser un entero positivo")

    if not isinstance(post.titulo, str) or not post.titulo.strip():
        errores.append("El titulo no puede estar vacio")

    if not isinstance(post.contenido, str) or not post.contenido.strip():
        errores.append("El contenido no puede estar vacio")

    if not isinstance(post.autor, Autor):
        errores.append("El autor no es valido")
    else:
        if not isinstance(post.autor.nombre, str) or not post.autor.nombre.strip():
            errores.append("El nombre del autor no puede estar vacio")

    if not isinstance(post.tags, list):
        errores.append("Los tags deben ser una lista")
    else:
        if not post.tags:
            errores.append("Debe ingresar al menos un tag")

        for tag in post.tags:
            if not isinstance(tag, str) or not tag.strip():
                errores.append("Hay un tag incorrecto")

    if post.estado not in estados_post:
        errores.append("El estado del post no es valido")

    return errores


def validar_posts(posts):
    print("\nValidacion de publicaciones:")

    if not posts:
        print("No hay publicaciones para validar")
        return

    for post in posts:
        errores = validar_post(post)

        if not errores:
            print(f"Post {post.id}: valido")
        else:
            print(f"Post {post.id}: contiene errores")

            for error in errores:
                print(f"  - {error}")
