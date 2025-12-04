# Aplicación de Búsqueda de Tareas por Imagen

Esta aplicación web extrae texto de una imagen y realiza una búsqueda en Google con el texto extraído.

## Requisitos

- Python 3
- Tesseract OCR

## Instalación

1.  **Clona el repositorio:**

    ```bash
    git clone <URL_DEL_REPOSITORIO>
    cd <NOMBRE_DEL_DIRECTORIO>
    ```

2.  **Crea un entorno virtual:**

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instala las dependencias de Python:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Instala Tesseract OCR:**

    -   **En Debian/Ubuntu:**

        ```bash
        sudo apt-get install tesseract-ocr
        ```

    -   **En macOS (usando Homebrew):**

        ```bash
        brew install tesseract
        ```

    -   **En Windows:**

        Descarga e instala Tesseract desde [aquí](https://github.com/UB-Mannheim/tesseract/wiki).

## Uso

Para usar la aplicación, necesitas una clave de API de Google y un ID de motor de búsqueda personalizado (CSE).

1.  **Obtén una clave de API de Google y un ID de CSE:**

    -   Sigue las instrucciones en la [documentación de la API de Búsqueda Personalizada](https://developers.google.com/custom-search/v1/overview) para obtener tus credenciales.

2.  **Inicia el servidor:**

    ```bash
    python app.py
    ```

3.  **Abre la aplicación en tu navegador:**

    -   Abre tu navegador web y ve a `http://127.0.0.1:5000`.
    -   Introduce tu clave de API y tu ID de CSE, sube una imagen de tu tarea y haz clic en "Buscar Respuestas".
