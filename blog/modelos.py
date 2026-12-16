
class Autor:
    def __init__(self, nombre, bio="", especialidad="", redes_sociales=None):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad

        if redes_sociales is None:
            self.redes_sociales = {}
        else:
            self.redes_sociales = redes_sociales

    def a_diccionario(self):
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }

    @classmethod
    def desde_diccionario(cls, datos):
        return cls(
            datos["nombre"],
            datos.get("bio", ""),
            datos.get("especialidad", ""),
            datos.get("redes_sociales", {})
        )


class Post:
    def __init__(self, id, titulo, contenido, autor, tags, estado, categoria=""):
        if not isinstance(autor, Autor):
            raise TypeError("El autor debe ser un objeto Autor")

        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado
        self.categoria = categoria

    def a_diccionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.a_diccionario(),
            "tags": self.tags,
            "estado": self.estado,
            "categoria": self.categoria
        }

    @classmethod
    def desde_diccionario(cls, datos):
        autor = Autor.desde_diccionario(datos["autor"])

        return cls(
            datos["id"],
            datos["titulo"],
            datos["contenido"],
            autor,
            datos["tags"],
            datos["estado"],
            datos.get("categoria", "")
        )


class Blog:
    def __init__(self):
        self.posts = []

    def listar_posts(self):
        return self.posts

    def buscar_por_titulo(self, titulo):
        resultados = []
        titulo = titulo.strip().lower()

        if not titulo:
            return resultados

        for post in self.posts:
            if titulo in post.titulo.lower():
                resultados.append(post)

        return resultados

    def filtrar_por_tag(self, tag):
        resultados = []
        tag = tag.strip().lower()

        if not tag:
            return resultados

        for post in self.posts:
            for etiqueta in post.tags:
                if tag == etiqueta.lower():
                    resultados.append(post)
                    break

        return resultados

    def agregar_post(self, post):
        if not isinstance(post, Post):
            raise TypeError("Se debe agregar un objeto Post")

        self.posts.append(post)

    def generar_id(self):
        ultimo_id = 0

        for post in self.posts:
            if post.id > ultimo_id:
                ultimo_id = post.id

        return ultimo_id + 1
   
    def validar_posts(self):
        from blog.validaciones import validar_posts

        validar_posts(self.posts)