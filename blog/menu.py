
from blog.modelos import Autor, Post
from blog.validaciones import validar_post


def mostrar_menu():
    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Crear nuevo post")
    print("5. Validar posts")
    print("6. Guardar posts en JSON")
    print("7. Salir")

    try:
        return int(input("Selecciona una opcion: "))
    except ValueError:
        print("Error: ingresa un numero.")
        return None


def pedir_titulo():
    return input("Buscar por titulo: ").strip()


def pedir_tag():
    return input("Ingresa un tag: ").strip()


def crear_post(blog):
    print("\n--- NUEVO POST ---")

    titulo = input("Titulo: ").strip()
    contenido = input("Contenido: ").strip()
    nombre = input("Nombre del autor: ").strip()
    bio = input("Bio del autor: ").strip()
    categoria = input("Categoria: ").strip()

    texto_tags = input("Tags separados por coma: ")

    tags = []

    for tag in texto_tags.split(","):
        if tag.strip():
            tags.append(tag.strip())

    print("Estados: borrador, publicado, archivado")
    estado = input("Estado: ").strip().lower()

    autor = Autor(nombre, bio)

    post = Post(
        blog.generar_id(),
        titulo,
        contenido,
        autor,
        tags,
        estado,
        categoria
    )

    errores = validar_post(post)

    if errores:
        print("\nNo se pudo crear el post:")

        for error in errores:
            print(f"- {error}")

        return

    blog.agregar_post(post)
    print("Post creado correctamente.")
