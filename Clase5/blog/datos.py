# Datos del Network Tech Blog
# 1. Datos iniciales
perfil_autor = {
    "nombre": "Braian Reyes",
    "bio": "Analista NOC y estudiante de Python.",
    "especialidad": "Redes y telecomunicaciones",
    "redes_sociales": ["LinkedIn", "GitHub"]
}

estados_post = ("borrador", "publicado", "archivado")
etiquetas_blog = {"Networking", "BGP", "Routing", "Fibra optica",
                  "GPON", "Tecnologia", "Networking"}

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
