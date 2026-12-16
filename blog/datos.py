
import json
from pathlib import Path
from blog.modelos import Post

ARCHIVO = Path(__file__).resolve().parent.parent / "posts.json"

estados_post = ("borrador", "publicado", "archivado")


def cargar_posts(archivo=ARCHIVO):
    posts = []

    try:
        with open(archivo, "r", encoding="utf-8") as archivo_json:
            datos = json.load(archivo_json)

        if not isinstance(datos, list):
            print("Error: el JSON debe contener una lista de posts.")
            return posts

        for datos_post in datos:
            try:
                post = Post.desde_diccionario(datos_post)

                if type(post.id) != int:
                    raise ValueError("ID incorrecto")

                if not isinstance(post.titulo, str):
                    raise ValueError("Titulo incorrecto")

                if not isinstance(post.tags, list):
                    raise ValueError("Tags incorrectos")

                for tag in post.tags:
                    if not isinstance(tag, str):
                        raise ValueError("Tag incorrecto")

                posts.append(post)

            except (KeyError, TypeError, ValueError, AttributeError) as error:
                print(f"No se pudo cargar un post: {error}")

    except FileNotFoundError:
        print("No existe el archivo JSON. Se inicia con un blog vacio.")

    except json.JSONDecodeError:
        print("El archivo JSON esta vacio o tiene datos incorrectos.")

    except (OSError, UnicodeError) as error:
        print(f"Error al leer el archivo: {error}")

    return posts


def guardar_posts(posts, archivo=ARCHIVO):
    datos = []

    try:
        for post in posts:
            if not isinstance(post, Post):
                raise TypeError("Se esperaba un objeto Post")

            datos.append(post.a_diccionario())

        contenido = json.dumps(datos, ensure_ascii=False, indent=4)

        archivo = Path(archivo)

        # Verificar el archivo antes de sobrescribirlo
        if archivo.exists():
            with open(archivo, "r", encoding="utf-8") as archivo_json:
                datos_anteriores = json.load(archivo_json)

            if not isinstance(datos_anteriores, list):
                print("No se puede guardar: formato JSON incorrecto.")
                return False

            for datos_post in datos_anteriores:
                post = Post.desde_diccionario(datos_post)

                if type(post.id) != int:
                    raise ValueError("ID incorrecto")

                if not isinstance(post.titulo, str):
                    raise ValueError("Titulo incorrecto")

                if not isinstance(post.tags, list):
                    raise ValueError("Tags incorrectos")

                for tag in post.tags:
                    if not isinstance(tag, str):
                        raise ValueError("Tag incorrecto")

        with open(archivo, "w", encoding="utf-8") as archivo_json:
            archivo_json.write(contenido)

        print("Posts guardados correctamente.")
        return True

    except json.JSONDecodeError:
        print("No se puede guardar: el archivo JSON esta dañado.")
        return False

    except (KeyError, TypeError, ValueError, AttributeError,
            OSError, UnicodeError) as error:
        print(f"Error al guardar los posts: {error}")
        return False
