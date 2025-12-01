from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
import os
import pandas as pd
import numpy as np
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from gensim.models import Word2Vec
import string
import json

# Configuración inicial
app = Flask(__name__, static_folder='static', template_folder='templates')
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Crear carpeta de subidas si no existe
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Descargar recursos de NLTK
nltk.download('punkt')
nltk.download('stopwords')

# Cargar datos de trabajos (simulados para el frontend)
def cargar_trabajos():
    # En una implementación real, esto vendría de tu base de datos o archivo CSV
    trabajos = [
        {"id": 1, "titulo": "Desarrollador Python", "empresa": "Tech Corp", "descripcion": "Buscamos desarrollador con experiencia en Python y Flask"},
        {"id": 2, "titulo": "Analista de Datos", "empresa": "Data Insights", "descripcion": "Se requiere experiencia en análisis de datos y Python"},
        # Agrega más trabajos según sea necesario
    ]
    return pd.DataFrame(trabajos)

# Función para limpiar texto
def limpiar_texto(texto):
    # Convertir a minúsculas
    texto = texto.lower()
    # Eliminar caracteres especiales y números
    texto = re.sub(r'[^a-zA-Záéíóúñ\s]', '', texto)
    # Eliminar espacios en blanco múltiples
    texto = ' '.join(texto.split())
    # Tokenización
    tokens = word_tokenize(texto, language='spanish')
    # Eliminar stopwords
    stop_words = set(stopwords.words('spanish'))
    tokens = [word for word in tokens if word not in stop_words]
    return ' '.join(tokens)

# Ruta principal
@app.route('/')
def index():
    return render_template('index.html')

# Ruta para subir archivos
@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No se ha subido ningún archivo'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No se ha seleccionado ningún archivo'}), 400
    
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Aquí iría el procesamiento real del CV
        # Por ahora, devolvemos trabajos de ejemplo
        trabajos = cargar_trabajos()
        
        # Simulamos el cálculo de similitud
        resultados = []
        for _, trabajo in trabajos.iterrows():
            # En una implementación real, aquí se calcularía la similitud con Word2Vec
            similitud = np.random.uniform(0.5, 0.99)  # Simulación de similitud
            resultados.append({
                'id': trabajo['id'],
                'titulo': trabajo['titulo'],
                'empresa': trabajo['empresa'],
                'similitud': round(similitud * 100, 2)
            })
        
        # Ordenar por similitud (mayor a menor)
        resultados_ordenados = sorted(resultados, key=lambda x: x['similitud'], reverse=True)[:10]
        
        return jsonify({
            'mensaje': 'CV procesado exitosamente',
            'resultados': resultados_ordenados
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
