from blog.validaciones import validar_post


# Listar todos los posts y advertir si hay errores.
def listar_posts(lista):
    print("\nPosts disponibles:")
    if not lista:
        print("No hay publicaciones.")

    for post in lista:
        if not isinstance(post, dict):
            print("- Post incorrecto: no es un diccionario.")
            continue
        autor = post.get("autor")
        nombre = autor.get("nombre", "Sin autor") if isinstance(autor, dict) else "Sin autor"
        print("-", post.get("titulo") or "Sin título", "| Autor:", nombre,
              "| Estado:", post.get("estado", "Sin estado"))
        valido, mensaje = validar_post(post)
        if not valido:
            print("  Advertencia:", mensaje)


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
