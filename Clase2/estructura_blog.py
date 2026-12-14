
# Preentrega 2 - Coderhouse
# Alumno: Braian Reyes
# Proyecto: Network Tech Blog
# Archivo: estructura_blog.py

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
# Se repite Networking para comprobar que el set elimina duplicados.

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
        "autor": perfil_autor,
        "categoria": "Networking",
        "tags": ["Networking", "Tecnologia"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Cómo funciona el protocolo BGP",
        "autor": perfil_autor,
        "categoria": "Protocolos de red",
        "tags": ["BGP", "Routing", "Networking"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Tecnología GPON y fibra óptica",
        "autor": perfil_autor,
        "categoria": "Telecomunicaciones",
        "tags": ["GPON", "Fibra optica"],
        "estado": "archivado"
    }
]

# 5. Verificación del acceso a datos

print("Autor del segundo post:", posts[1]["autor"]["nombre"])

print("\nEstados posibles de un post:")
print(estados_post)

print("\nEtiquetas únicas del blog:")
print(etiquetas_blog)

print("\nLista de posts guardados:")
print(posts)
