
from django.test import SimpleTestCase
from django.urls import reverse
from django.contrib.staticfiles import finders


class BlogTests(SimpleTestCase):

    # Pruebas de acceso a las paginas

    def test_inicio_estado_200(self):
        respuesta = self.client.get(reverse('posts:inicio'))
        self.assertEqual(respuesta.status_code, 200)

    def test_acerca_estado_200(self):
        respuesta = self.client.get(reverse('posts:acerca'))
        self.assertEqual(respuesta.status_code, 200)

    # Pruebas de templates

    def test_template_inicio(self):
        respuesta = self.client.get(reverse('posts:inicio'))
        self.assertTemplateUsed(respuesta, 'posts/inicio.html')

    def test_template_acerca(self):
        respuesta = self.client.get(reverse('posts:acerca'))
        self.assertTemplateUsed(respuesta, 'posts/acerca.html')

    def test_herencia_template_base(self):
        inicio = self.client.get(reverse('posts:inicio'))
        acerca = self.client.get(reverse('posts:acerca'))

        self.assertTemplateUsed(inicio, 'posts/base.html')
        self.assertTemplateUsed(acerca, 'posts/base.html')

    # Pruebas de contenido

    def test_contenido_inicio(self):
        respuesta = self.client.get(reverse('posts:inicio'))
        self.assertContains(
            respuesta,
            'Bienvenido a Network Tech Blog'
        )

    def test_contenido_acerca(self):
        respuesta = self.client.get(reverse('posts:acerca'))
        self.assertContains(respuesta, 'Braian Walter Reyes')

    # Pruebas de rutas y navegacion

    def test_resolucion_urls(self):
        self.assertEqual(reverse('posts:inicio'), '/')
        self.assertEqual(reverse('posts:acerca'), '/acerca/')

    def test_menu_navegacion(self):
        for pagina in ['posts:inicio', 'posts:acerca']:
            respuesta = self.client.get(reverse(pagina))

            self.assertContains(respuesta, 'href="/"')
            self.assertContains(respuesta, 'href="/acerca/"')

    # Pruebas de archivos estaticos

    def test_archivo_css_existe(self):
        archivo = finders.find('posts/css/estilos.css')
        self.assertIsNotNone(archivo)

    def test_css_vinculado(self):
        for pagina in ['posts:inicio', 'posts:acerca']:
            respuesta = self.client.get(reverse(pagina))

            self.assertContains(
                respuesta,
                '/static/posts/css/estilos.css'
            )

    # Prueba de una ruta inexistente

    def test_ruta_inexistente(self):
        respuesta = self.client.get('/pagina-inexistente/')
        self.assertEqual(respuesta.status_code, 404)
