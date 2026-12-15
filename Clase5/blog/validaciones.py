from blog.datos import estados_post


# 3. Validar la estructura y los tipos de datos de un post.
def validar_post(post):
    if not isinstance(post, dict):
        return False, "El post debe ser un diccionario."

    claves = ("id", "titulo", "contenido", "autor", "tags", "estado")
    for clave in claves:
        if clave not in post:
            return False, "Falta la clave: " + clave

    if not isinstance(post["id"], int):
        return False, "El id debe ser un número entero."

    for campo in ("titulo", "contenido"):
        if not isinstance(post[campo], str) or not post[campo].strip():
            return False, "El campo " + campo + " está vacío o no es texto."

    autor = post["autor"]
    if not isinstance(autor, dict):
        return False, "El autor debe ser un diccionario."

    nombre = autor.get("nombre")
    if not isinstance(nombre, str) or not nombre.strip():
        return False, "El autor no tiene un nombre válido."

    if not isinstance(post["tags"], list):
        return False, "Los tags deben ser una lista."

    for etiqueta in post["tags"]:
        if not isinstance(etiqueta, str) or not etiqueta.strip():
            return False, "Cada tag debe ser un texto no vacío."

    if post["estado"] not in estados_post:
        return False, "El estado no es válido."

    return True, "Válido"


def validar_posts(lista):
    print("\nValidación de publicaciones:")
    for numero, post in enumerate(lista, 1):
        valido, mensaje = validar_post(post)
        if valido:
            print(f"Post {numero}: válido")
        else:
            print(f"Post {numero}: error - {mensaje}")
