

# Preentrega 4 - Coderhouse
# Alumno: Braian Reyes
# Proyecto: Network Tech Blog

# 1. Datos iniciales

perfil_autor = {
    "nombre": "Braian Reyes",
    "bio": "Analista NOC y estudiante de Python.",
    "especialidad": "Redes y telecomunicaciones",
    "redes_sociales": ["LinkedIn", "GitHub"]
}

estados_post = ("borrador", "publicado", "archivado")

etiquetas_blog = {
    "Networking", "BGP", "Routing", "Fibra optica",
    "GPON", "Tecnologia", "Networking"
}

posts = [
    {
        "id": 1,
        "titulo": "Introducción a las redes informáticas",
        "contenido": "Las redes informáticas permiten conectar dispositivos y compartir información mediante protocolos de comunicación.",
        "autor": perfil_autor,
        "categoria": "Networking",
        "tags": ["Networking", "Tecnologia"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Cómo funciona el protocolo BGP",
        "contenido": "BGP es un protocolo de enrutamiento que permite intercambiar información de rutas entre sistemas autónomos.",
        "autor": perfil_autor,
        "categoria": "Protocolos de red",
        "tags": ["BGP", "Routing", "Networking"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Tecnología GPON y fibra óptica",
        "contenido": "GPON permite brindar servicios de telecomunicaciones mediante una red óptica pasiva de alta velocidad.",
        "autor": perfil_autor,
        "categoria": "Telecomunicaciones",
        "tags": ["GPON", "Fibra optica"],
        "estado": "archivado"
    },

    # Post incorrecto intencionalmente para probar la validación.

    {
        "id": 4,
        "titulo": "Introducción al enrutamiento IP",
        "contenido": "",
        "autor": perfil_autor,
        "categoria": "Networking",
        "tags": ["Routing"],
        "estado": "borrador"
    }
]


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


# 4. Listar publicaciones válidas y avisar si hay errores.

def listar_posts(lista):
    print("\nPosts disponibles:")

    if not lista:
        print("No hay publicaciones.")

    for post in lista:
        valido, mensaje = validar_post(post)

        if valido:
            print("-", post["titulo"], "| Autor:", post["autor"]["nombre"])
        else:
            print("- Post omitido:", mensaje)


# 5. Buscar publicaciones válidas por título.

def buscar_por_titulo(lista, termino):
    termino = termino.strip().lower()
    resultados = []

    if not termino:
        print("Ingresá un término de búsqueda.")
        return resultados

    for post in lista:
        valido, mensaje = validar_post(post)

        if valido and termino in post["titulo"].lower():
            resultados.append(post)

    if resultados:
        listar_posts(resultados)
    else:
        print("No se encontraron publicaciones.")

    return resultados


# 6. Filtrar publicaciones válidas por tag exacto.

def filtrar_por_tag(lista, tag):
    tag = tag.strip().lower()
    resultados = []

    if not tag:
        print("Ingresá una etiqueta.")
        return resultados

    for post in lista:
        valido, mensaje = validar_post(post)

        if valido:
            for etiqueta in post["tags"]:
                if tag == etiqueta.lower():
                    resultados.append(post)
                    break

    if resultados:
        listar_posts(resultados)
    else:
        print("No se encontraron publicaciones con ese tag.")

    return resultados


# 7. Ejecución principal del sistema.

if __name__ == "__main__":

    while True:

        opcion = mostrar_menu()

        if opcion == 1:
            listar_posts(posts)

        elif opcion == 2:
            termino = input("Buscar por titulo: ")
            buscar_por_titulo(posts, termino)

        elif opcion == 3:
            tag = input("Ingresá un tag: ")
            filtrar_por_tag(posts, tag)

        elif opcion == 4:
            print("\nValidación de publicaciones:")

            numero = 1

            for post in posts:
                valido, mensaje = validar_post(post)

                if valido:
                    print(f"Post {numero}: válido")
                else:
                    print(f"Post {numero}: error - {mensaje}")

                numero += 1

        elif opcion == 5:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break

        elif opcion is not None:
            print("Opción inválida, intenta de nuevo")
