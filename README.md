# Aplicación de Búsqueda de Tareas por Imagen

Esta aplicación extrae texto de una imagen y realiza una búsqueda en Google con el texto extraído.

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

1.  **Obtén una clave de API de Google:**

    -   Ve a la [Consola de APIs de Google](https://console.developers.google.com/).
    -   Crea un nuevo proyecto.
    -   Activa la **API de Búsqueda Personalizada**.
    -   Crea credenciales y obtén tu clave de API.

2.  **Obtén un ID de motor de búsqueda personalizado (CSE):**

    -   Ve al [Panel de Control del Motor de Búsqueda Personalizado](https://cse.google.com/cse/all).
    -   Añade un nuevo motor de búsqueda.
    -   Configúralo para buscar en toda la web.
    -   Obtén tu ID de motor de búsqueda.

3.  **Ejecuta la aplicación:**

    ```bash
    python app.py <RUTA_DE_LA_IMAGEN> <TU_CLAVE_DE_API> <TU_ID_DE_CSE>
    ```

    Por ejemplo:

    ```bash
    python app.py mi_tarea.png TU_CLAVE_DE_API_AQUI TU_ID_DE_CSE_AQUI
    ```
