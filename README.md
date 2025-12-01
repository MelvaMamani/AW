# Analizador de CV - Sistema de Recomendación de Empleo

Aplicación web que analiza tu CV y te recomienda los trabajos que mejor se adaptan a tu perfil profesional.

## Características

- Interfaz intuitiva para cargar tu CV en formato PDF
- Procesamiento inteligente del texto del CV
- Sistema de recomendación basado en similitud de texto
- Visualización clara de los trabajos recomendados
- Diseño responsivo que funciona en cualquier dispositivo

## Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional, para clonar el repositorio)

## Instalación

1. Clona el repositorio:
   ```bash
   git clone https://github.com/MelvaMamani/AW.git
   cd AW
   ```

2. Crea y activa un entorno virtual (recomendado):
   ```bash
   # En Windows
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

1. Inicia la aplicación:
   ```bash
   python app.py
   ```

2. Abre tu navegador y ve a:
   ```
   http://127.0.0.1:5000
   ```

3. Arrastra tu CV en formato PDF al área designada o haz clic para seleccionar un archivo.

4. Espera a que se procese tu CV y revisa las ofertas de trabajo recomendadas.

## Estructura del Proyecto

- `app.py` - Aplicación principal de Flask
- `requirements.txt` - Dependencias del proyecto
- `templates/` - Plantillas HTML
  - `index.html` - Interfaz de usuario principal
- `static/` - Archivos estáticos (CSS, JS, imágenes)
- `uploads/` - Directorio donde se guardan temporalmente los archivos subidos

## Tecnologías Utilizadas

- Backend: Python, Flask
- Frontend: HTML5, CSS3, JavaScript, TailwindCSS
- Procesamiento de texto: NLTK, Gensim
- Análisis de datos: Pandas, NumPy, scikit-learn

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Contribuir

Las contribuciones son bienvenidas. Por favor, envía un Pull Request con tus mejoras.

---

Desarrollado por [Tu Nombre] - 2025
