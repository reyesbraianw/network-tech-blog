# Network Tech Blog — Preentrega 5

Autor: Braian Reyes. Sistema de blog por consola sobre redes y telecomunicaciones, organizado en módulos y paquetes. Requiere Python 3, sin dependencias externas.

## Ejecución

Desde la raíz del repositorio:

```powershell
cd Clase5
python main.py
```

## Organización

- `main.py`: coordina el menú y las llamadas a funciones.
- `blog/__init__.py`: identifica el paquete.
- `blog/datos.py`: perfil del autor, estados, etiquetas y posts.
- `blog/menu.py`: menú y entradas del usuario.
- `blog/operaciones.py`: listado, búsqueda y filtrado.
- `blog/validaciones.py`: reglas de validación y reporte de errores.

## Menú

1. Listar posts con título, autor y estado.
2. Buscar por título (coincidencia parcial, sin distinguir mayúsculas).
3. Filtrar por tag exacto (sin distinguir mayúsculas).
4. Validar publicaciones.
5. Salir.

El cuarto post tiene contenido vacío intencionalmente. Se muestra con advertencia en el listado; las búsquedas y filtros incluyen únicamente posts válidos. Los datos se mantienen en memoria.
