
# Network Tech Blog

Proyecto desarrollado por Braian Reyes durante el curso de Python de Coderhouse.

## Descripción

Sistema de blog interactivo por consola orientado a redes, tecnología y telecomunicaciones.

En esta entrega se incorporó Programación Orientada a Objetos (POO) y persistencia de datos mediante archivos JSON, continuando con el proyecto desarrollado en los módulos anteriores.

## Tecnologías utilizadas

- Python 3
- Programación Orientada a Objetos
- JSON
- Visual Studio Code
- Git y GitHub

## Funcionalidades

- Listar publicaciones.
- Buscar publicaciones por título.
- Filtrar publicaciones por etiquetas.
- Crear nuevas publicaciones.
- Validar los datos de los posts.
- Guardar y recuperar publicaciones desde un archivo JSON.
- Manejar errores de entrada y de archivos.

Las búsquedas y los filtros no distinguen entre mayúsculas y minúsculas.

## Estructura del proyecto

```text
network-tech-blog/
├── blog/
│   ├── __init__.py
│   ├── datos.py
│   ├── menu.py
│   ├── modelos.py
│   ├── operaciones.py
│   └── validaciones.py
├── tests/
│   ├── __init__.py
│   └── test_blog.py
├── main.py
├── posts.json
├── README.md
└── .gitignore
```

## Clases principales

### Autor

Representa al autor de una publicación. Contiene su nombre, biografía, especialidad y redes sociales.

### Post

Representa una publicación del blog. Contiene un ID, título, contenido, autor, etiquetas, estado y categoría.

Cada Post tiene asociado un objeto de la clase Autor.

### Blog

Administra una lista de objetos Post y contiene los métodos para listar, buscar, filtrar, agregar y validar publicaciones.

## Organización de los módulos

- modelos.py: contiene las clases Autor, Post y Blog.
- datos.py: se encarga de cargar y guardar los posts en JSON.
- menu.py: muestra el menú y solicita datos al usuario.
- operaciones.py: muestra las publicaciones por consola.
- validaciones.py: verifica los datos y acumula los errores encontrados.
- main.py: conecta los módulos y ejecuta el programa.

## Persistencia de datos

Las publicaciones se almacenan en el archivo posts.json.

Al iniciar el programa, los diccionarios del archivo JSON se convierten en objetos Autor y Post.

Para guardar las publicaciones, los objetos se convierten nuevamente en diccionarios mediante el método a_diccionario().

El guardado se realiza manualmente desde la opción 6 del menú.

Si el archivo no existe, el programa inicia con un blog vacío. También se realizan controles para evitar sobrescribir archivos con errores de formato o reconstrucción.

## Cómo ejecutar el programa

Desde la raíz del proyecto, ejecutar:

```bash
python main.py
```

No es necesario instalar librerías externas.

## Menú principal

1. Ver todos los posts.
2. Buscar por título.
3. Filtrar por tag.
4. Crear nuevo post.
5. Validar posts.
6. Guardar posts en JSON.
7. Salir.

## Pruebas automáticas

Se incorporaron pruebas utilizando assert para comprobar el funcionamiento de las clases, las búsquedas, los filtros, las validaciones, el menú y la persistencia JSON.

Para ejecutar las pruebas:

```bash
python -m tests.test_blog
```

Las pruebas de archivos utilizan carpetas temporales para no modificar las publicaciones originales.

Se mantiene una publicación con contenido vacío para demostrar el funcionamiento de las validaciones.

## Evolución del proyecto

- Clase 2: estructuras de datos.
- Clase 3: sistema interactivo por consola.
- Clase 4: funciones, validaciones y manejo de errores.
- Clase 5: organización modular, paquetes e imports.
- Clase 6: programación orientada a objetos, persistencia JSON y pruebas automáticas.

En esta última entrega también se reorganizó el proyecto en la raíz del repositorio y se mejoraron las validaciones para informar varios errores simultáneamente.

Las entregas anteriores se conservan en el historial de Git y mediante las etiquetas preentrega-4 y preentrega-5.

## Autor

Braian Reyes

Analista NOC y estudiante de Python.
