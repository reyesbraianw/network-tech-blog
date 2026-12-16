
from blog.validaciones import validar_post


def mostrar_posts(posts):
    if not posts:
        print("No se encontraron publicaciones.")
        return

    print("\nPosts disponibles:")

    for post in posts:
        print(f"- {post.titulo} | Autor: {post.autor.nombre} | Estado: {post.estado}")

        errores = validar_post(post)

        for error in errores:
            print(f"  Advertencia: {error}")
