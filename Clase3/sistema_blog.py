
# Preentrega 3 - Coderhouse
# Alumno: Braian Reyes
# Proyecto: Network Tech Blog
# Archivo: sistema_blog.py

# 1. Perfil del autor

perfil_autor = {
    "nombre": "Braian Reyes",
    "bio": "Analista NOC y estudiante de Python.",
    "especialidad": "Redes y telecomunicaciones",
    "redes_sociales": ["LinkedIn", "GitHub"]
}

# 2. Estados posibles de las publicaciones

estados_post = ("borrador", "publicado", "archivado")

# 3. Etiquetas del blog

etiquetas_blog = {
    "Networking",
    "BGP",
    "Routing",
    "Fibra optica",
    "GPON",
    "Tecnologia",
    "Networking"
}

# 4. Lista de publicaciones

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
    }
]

# 5. Menú principal del sistema

while True:

    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Salir")

    opcion = input("Seleccioná una opción: ").strip()

    # Opción 1: Mostrar todos los posts y sus autores

    if opcion == "1":

        print("\nPosts disponibles:")

        for post in posts:
            print("-", post["titulo"], "| Autor:", post["autor"]["nombre"])

    # Opción 2: Buscar publicaciones por título

    elif opcion == "2":

        busqueda = input("Buscar por titulo: ").strip().lower()
        encontrado = False

        if busqueda == "":
            print("Ingresá un término de búsqueda.")

        else:
            print("\nResultados de la búsqueda:")

            for post in posts:
                if busqueda in post["titulo"].lower():
                    print("-", post["titulo"])
                    encontrado = True

            if not encontrado:
                print("No se encontraron publicaciones.")

    # Opción 3: Filtrar publicaciones por tag

    elif opcion == "3":

        tag_buscado = input("Ingresá un tag: ").strip().lower()
        encontrado = False

        if tag_buscado == "":
            print("Ingresá una etiqueta.")

        else:
            print("\nPosts con el tag", tag_buscado + ":")

            for post in posts:
                for tag in post["tags"]:
                    if tag_buscado == tag.lower():
                        print("-", post["titulo"])
                        encontrado = True
                        break

            if not encontrado:
                print("No se encontraron publicaciones con ese tag.")

    # Opción 4: Finalizar el programa

    elif opcion == "4":

        print("\nGracias por usar el sistema del blog. ¡Hasta luego!")
        break

    # Manejo de opciones inválidas

    else:

        print("Opción inválida, intenta de nuevo")
