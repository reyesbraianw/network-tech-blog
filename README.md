
# Network Tech Blog

Proyecto desarrollado durante el curso de Python de Coderhouse.

Network Tech Blog es un proyecto de blog orientado a redes,
telecomunicaciones, infraestructura tecnologica y operaciones NOC.

En esta etapa se realiza la transicion de una aplicacion por consola
desarrollada en Python a un proyecto web utilizando Django.

## Preentrega 7 - Inicializacion de Django

El objetivo de esta entrega es crear y configurar la estructura
base del proyecto Django, dejando preparado el entorno para
incorporar nuevas funcionalidades en las proximas entregas.

## Tecnologias utilizadas

- Python 3.14.8
- Django 6.0.11
- SQLite
- Git y GitHub
- Visual Studio Code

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
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

## Instalacion y ejecucion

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

## Aplicacion posts

La aplicacion `posts` fue creada mediante el comando:

```bash
python manage.py startapp posts
```

Se encuentra registrada en `INSTALLED_APPS` mediante:

```python
'posts.apps.PostsConfig',
```

Su objetivo sera centralizar las funcionalidades relacionadas
con las publicaciones del blog en futuras entregas.

## Configuracion regional

El proyecto se encuentra configurado con:

```python
LANGUAGE_CODE = 'es-ar'
TIME_ZONE = 'America/Argentina/Buenos_Aires'
USE_I18N = True
USE_TZ = True
```

## Base de datos

Se utiliza SQLite como base de datos local de desarrollo.

El archivo `db.sqlite3` no se incluye en el repositorio,
ya que se genera localmente al ejecutar las migraciones.

## Verificaciones realizadas

- Instalacion y comprobacion de Django.
- Creacion del proyecto y la aplicacion posts.
- Registro de la aplicacion en INSTALLED_APPS.
- Validacion del idioma y la zona horaria.
- Aplicacion de las migraciones iniciales.
- Comprobacion del servidor mediante una solicitud HTTP exitosa.
- Verificacion de los archivos excluidos por .gitignore.

Para comprobar la configuracion general:

```bash
python manage.py check
```

## Evolucion del proyecto

| Entrega | Contenido |
| --- | --- |
| Preentrega 4 | Funciones y validaciones |
| Preentrega 5 | Modularizacion y organizacion del codigo |
| Preentrega 6 | Programacion orientada a objetos y persistencia JSON |
| Preentrega 7 | Inicializacion y configuracion de Django |

Las versiones anteriores se encuentran disponibles mediante
las etiquetas de Git del repositorio:

- preentrega-4
- preentrega-5
- preentrega-6

## Alcance actual

Esta entrega incluye exclusivamente la estructura inicial
del proyecto Django y su configuracion.

Los modelos propios, vistas, plantillas, formularios y
funcionalidades del blog se desarrollaran en futuras etapas.

## Autor

Braian Walter Reyes

Estudiante de Python - Coderhouse

GitHub: https://github.com/reyesbraianw
