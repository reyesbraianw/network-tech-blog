
# Network Tech Blog

Proyecto desarrollado durante el curso de Python de Coderhouse.

Network Tech Blog es un sitio web orientado a redes,
telecomunicaciones, infraestructura tecnológica y operaciones NOC.

El proyecto evoluciona progresivamente desde una aplicación
por consola en Python hasta una aplicación web utilizando Django.

## Preentrega 8 - URLs, Templates y Static

El objetivo de esta entrega es implementar la primera versión
visual y navegable del blog, integrando rutas, vistas,
templates HTML y archivos estáticos.

## Tecnologías utilizadas

- Python 3.14.8
- Django 6.0.11
- HTML5
- CSS3
- SQLite
- Git y GitHub
- Visual Studio Code

## Funcionalidades implementadas

- Página de inicio con presentación del blog.
- Página Acerca de con información del autor y del proyecto.
- Menú de navegación entre ambas páginas.
- Rutas organizadas dentro de la aplicación posts.
- Vistas basadas en funciones utilizando render().
- Template base reutilizable.
- Herencia de templates HTML.
- Archivos estáticos organizados por aplicación.
- Diseño visual mediante CSS personalizado.
- Pruebas automáticas utilizando Django.

## Estructura del proyecto

```text
network-tech-blog/
├── blog_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── posts/
│   ├── migrations/
│   │   └── __init__.py
│   ├── static/
│   │   └── posts/
│   │       └── css/
│   │           └── estilos.css
│   ├── templates/
│   │   └── posts/
│   │       ├── base.html
│   │       ├── inicio.html
│   │       └── acerca.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/reyesbraianw/network-tech-blog.git
cd network-tech-blog
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux o macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 5. Aplicar las migraciones iniciales

```bash
python manage.py migrate
```

### 6. Ejecutar el servidor de desarrollo

```bash
python manage.py runserver
```

Abrir el navegador e ingresar a:

http://127.0.0.1:8000/

Para detener el servidor, presionar Ctrl + C.

## Rutas disponibles

| Ruta | Nombre | Descripción |
| --- | --- | --- |
| / | posts:inicio | Página principal del blog |
| /acerca/ | posts:acerca | Información del autor y del proyecto |

Las rutas de la aplicación posts se conectan con el proyecto
principal mediante la función include().

## Arquitectura y funcionamiento

El proyecto implementa el flujo básico de Django:

```text
Navegador
    |
    v
blog_project/urls.py
    |
    v
posts/urls.py
    |
    v
posts/views.py
    |
    v
Template HTML
    |
    v
Respuesta al navegador
```

Las vistas reciben una petición HTTP y utilizan render()
para devolver el template correspondiente.

El navegador solicita el archivo CSS referenciado en el
template base para aplicar los estilos visuales.

## Templates

El archivo base.html contiene la estructura HTML general,
el encabezado, el menú de navegación, el enlace al CSS
y el pie de página.

Los archivos inicio.html y acerca.html extienden
la plantilla base mediante la herencia de templates.

Esta organización permite reutilizar componentes
y evitar la duplicación de código HTML.

## Archivos estáticos

El archivo de estilos se encuentra en:

```text
posts/static/posts/css/estilos.css
```

Se vincula desde base.html utilizando el sistema
de archivos estáticos de Django.

El CSS define la presentación general del sitio,
los colores, la navegación, las tarjetas y las secciones.

## Configuración regional

```python
LANGUAGE_CODE = 'es-ar'
TIME_ZONE = 'America/Argentina/Buenos_Aires'
USE_I18N = True
USE_TZ = True
```

## Base de datos

Se utiliza SQLite como base de datos local de desarrollo.

El archivo db.sqlite3 no se incluye en el repositorio,
ya que se genera localmente al ejecutar las migraciones.

En esta entrega no se implementan modelos propios
ni operaciones de persistencia de publicaciones.

## Pruebas automáticas

Las pruebas se encuentran en posts/tests.py y utilizan
SimpleTestCase de Django, sin requerir acceso a la base de datos.

Para ejecutar las pruebas:

```bash
python manage.py test posts -v 2
```

Se implementaron 12 pruebas automáticas que verifican:

- Acceso correcto a ambas páginas.
- Códigos de respuesta HTTP.
- Uso de los templates correspondientes.
- Herencia del template base.
- Contenido de las páginas.
- Resolución de las rutas.
- Enlaces de navegación.
- Existencia del archivo CSS.
- Vinculación del CSS en ambas páginas.
- Comportamiento ante rutas inexistentes.

Resultado de la ejecución:

```text
Ran 12 tests
OK
```

## Verificaciones adicionales

Comprobar la configuración del proyecto:

```bash
python manage.py check
```

Comprobar las dependencias instaladas:

```bash
python -m pip check
```

Localizar el archivo CSS:

```bash
python manage.py findstatic posts/css/estilos.css
```

También se verificó mediante las herramientas de desarrollo
del navegador que el archivo CSS responde con código HTTP 200
y que los estilos se aplican correctamente.

## Evolución del proyecto

| Entrega | Contenido |
| --- | --- |
| Preentrega 4 | Funciones y validaciones |
| Preentrega 5 | Modularización y organización del código |
| Preentrega 6 | Programación orientada a objetos y persistencia JSON |
| Preentrega 7 | Inicialización y configuración de Django |
| Preentrega 8 | URLs, vistas, templates, CSS y pruebas automáticas |

Las versiones anteriores se encuentran disponibles mediante
las etiquetas de Git del repositorio:

- preentrega-4
- preentrega-5
- preentrega-6
- preentrega-7

## Próximas etapas

- Implementación de modelos propios.
- Persistencia de publicaciones en la base de datos.
- Listado dinámico de publicaciones.
- Formularios.
- Nuevas funcionalidades del blog.

## Autor

Braian Walter Reyes

Estudiante de Python - Coderhouse

GitHub: https://github.com/reyesbraianw
