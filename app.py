import cv2
import pytesseract
import argparse
from googleapiclient.discovery import build

def extract_text_from_image(image_path):
    """
    Extrae el texto de una imagen usando OCR.

    Args:
        image_path: La ruta de la imagen.

    Returns:
        El texto extraído de la imagen.
    """
    try:
        image = cv2.imread(image_path)
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray_image)
        return text
    except Exception as e:
        return f"Error al procesar la imagen: {e}"

def search_text(api_key, cse_id, query):
    """
    Busca un texto usando la API de búsqueda personalizada de Google.

    Args:
        api_key: Tu clave de API de Google.
        cse_id: Tu ID de motor de búsqueda personalizado.
        query: El texto a buscar.

    Returns:
        Los resultados de la búsqueda.
    """
    try:
        service = build("customsearch", "v1", developerKey=api_key)
        res = service.cse().list(q=query, cx=cse_id).execute()
        return res.get('items', [])
    except Exception as e:
        return f"Error al realizar la búsqueda: {e}"

def main():
    """
    Función principal de la aplicación.
    """
    parser = argparse.ArgumentParser(description="Extrae texto de una imagen y lo busca en Google.")
    parser.add_argument("image_path", help="La ruta de la imagen a procesar.")
    parser.add_argument("api_key", help="Tu clave de API de Google.")
    parser.add_argument("cse_id", help="Tu ID de motor de búsqueda personalizado.")

    args = parser.parse_args()

    # Extrae el texto de la imagen
    extracted_text = extract_text_from_image(args.image_path)
    if extracted_text.startswith("Error"):
        print(extracted_text)
        return

    print(f"Texto extraído: {extracted_text}")

    # Busca el texto en Google
    search_results = search_text(args.api_key, args.cse_id, extracted_text)
    if isinstance(search_results, str) and search_results.startswith("Error"):
        print(search_results)
        return

    if not search_results:
        print("No se encontraron resultados.")
        return

    print("Resultados de la búsqueda:")
    for i, result in enumerate(search_results, 1):
        print(f"{i}. {result['title']}")
        print(f"   {result['link']}")
        print(f"   {result['snippet']}")
        print("-" * 20)

if __name__ == "__main__":
    main()
