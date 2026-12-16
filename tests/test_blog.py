
from tempfile import TemporaryDirectory
from pathlib import Path

from blog.modelos import Autor, Post, Blog
from blog.validaciones import validar_post
from blog.datos import cargar_posts, guardar_posts


def crear_blog_prueba():
    autor = Autor("Braian Reyes", "Analista NOC")

    post1 = Post(
        1,
        "Protocolo BGP",
        "Introduccion a BGP",
        autor,
        ["BGP", "Networking"],
        "publicado"
    )

    post2 = Post(
        2,
        "Tecnologia GPON",
        "Introduccion a fibra optica",
        autor,
        ["GPON", "Fibra optica"],
        "borrador"
    )

    blog = Blog()
    blog.agregar_post(post1)
    blog.agregar_post(post2)

    return blog


def probar_listado():
    blog = crear_blog_prueba()

    assert len(blog.listar_posts()) == 2
    assert isinstance(blog.posts[0], Post)
    assert isinstance(blog.posts[0].autor, Autor)

    print("Prueba de listado: OK")


def probar_busqueda():
    blog = crear_blog_prueba()

    assert len(blog.buscar_por_titulo("bgp")) == 1
    assert len(blog.buscar_por_titulo("BGP")) == 1
    assert blog.buscar_por_titulo("Minecraft") == []
    assert blog.buscar_por_titulo("") == []

    print("Prueba de busqueda: OK")


def probar_filtrado():
    blog = crear_blog_prueba()

    assert len(blog.filtrar_por_tag("NETWORKING")) == 1
    assert len(blog.filtrar_por_tag("networking")) == 1
    assert blog.filtrar_por_tag("Minecraft") == []
    assert blog.filtrar_por_tag("") == []

    print("Prueba de filtrado: OK")


def probar_validaciones():
    blog = crear_blog_prueba()

    assert validar_post(blog.posts[0]) == []

    autor = Autor("")
    post = Post(0, "", "", autor, [], "incorrecto")

    errores = validar_post(post)

    assert len(errores) == 6

    print("Prueba de validaciones: OK")


def probar_creacion():
    blog = crear_blog_prueba()
    autor = Autor("Braian Reyes")

    post = Post(
        blog.generar_id(),
        "Protocolo MPLS",
        "Transporte mediante etiquetas",
        autor,
        ["MPLS"],
        "borrador"
    )

    blog.agregar_post(post)

    assert len(blog.listar_posts()) == 3
    assert post.id == 3
    assert blog.generar_id() == 4

    print("Prueba de creacion: OK")


def probar_json():
    blog = crear_blog_prueba()

    with TemporaryDirectory() as carpeta:
        archivo = Path(carpeta) / "posts_test.json"

        assert guardar_posts(blog.listar_posts(), archivo)

        posts = cargar_posts(archivo)

        assert len(posts) == 2
        assert isinstance(posts[0], Post)
        assert isinstance(posts[0].autor, Autor)
        assert posts[0].titulo == "Protocolo BGP"
        assert posts[0].autor.nombre == "Braian Reyes"

        assert posts[0].a_diccionario() == blog.posts[0].a_diccionario()

    print("Prueba de persistencia JSON: OK")


def probar_errores_json():
    blog = crear_blog_prueba()

    with TemporaryDirectory() as carpeta:
        archivo = Path(carpeta) / "posts_test.json"

        # Archivo inexistente
        assert cargar_posts(archivo) == []

        # Archivo vacio
        archivo.write_text("", encoding="utf-8")
        assert cargar_posts(archivo) == []
        assert guardar_posts(blog.posts, archivo) is False

        # JSON incorrecto
        archivo.write_text("JSON incorrecto", encoding="utf-8")
        assert cargar_posts(archivo) == []
        assert guardar_posts(blog.posts, archivo) is False
        assert archivo.read_text(encoding="utf-8") == "JSON incorrecto"

        # Diccionario incompleto
        archivo.write_text('[{"id": 1}]', encoding="utf-8")
        assert cargar_posts(archivo) == []
        assert guardar_posts(blog.posts, archivo) is False

        # Formato incorrecto
        archivo.write_text("{}", encoding="utf-8")
        assert cargar_posts(archivo) == []
        assert guardar_posts(blog.posts, archivo) is False

        # Intento de guardar un objeto incorrecto
        archivo.unlink()
        assert guardar_posts(["Post incorrecto"], archivo) is False
        assert not archivo.exists()

    print("Prueba de errores JSON: OK")


def probar_menu():
    from unittest.mock import patch
    from blog.menu import mostrar_menu, crear_post

    with patch("builtins.input", return_value="1"):
        assert mostrar_menu() == 1

    with patch("builtins.input", return_value="hola"):
        assert mostrar_menu() is None

    blog = crear_blog_prueba()

    entradas = [
        "Protocolo OSPF",
        "Protocolo de enrutamiento",
        "Braian Reyes",
        "Analista NOC",
        "Redes",
        "OSPF, Networking",
        "publicado"
    ]

    with patch("builtins.input", side_effect=entradas):
        crear_post(blog)

    assert len(blog.posts) == 3
    assert blog.posts[-1].titulo == "Protocolo OSPF"

    with patch("builtins.input", side_effect=[""] * 7):
        crear_post(blog)

    assert len(blog.posts) == 3

    print("Prueba de menu: OK")


if __name__ == "__main__":
    probar_listado()
    probar_busqueda()
    probar_filtrado()
    probar_validaciones()
    probar_creacion()
    probar_json()
    probar_errores_json()
    probar_menu()

    print("\nTodas las pruebas fueron exitosas.")