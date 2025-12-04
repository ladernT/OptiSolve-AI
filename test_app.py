import pytest
from app import app
from unittest.mock import patch, MagicMock
import io

@pytest.fixture
def client():
    """Configura el cliente de pruebas de Flask."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

@patch('app.extract_text_from_image')
@patch('app.search_text')
def test_process_image_success(mock_search_text, mock_extract_text, client):
    """Prueba el endpoint /api/process-image con una petición exitosa."""
    # Configurar los mocks
    mock_extract_text.return_value = 'Texto de prueba'
    mock_search_text.return_value = [{'title': 'Resultado de Búsqueda', 'link': 'http://ejemplo.com', 'snippet': 'Descripción.'}]

    # Simular los datos del formulario
    data = {
        'image': (io.BytesIO(b"contenido de imagen falso"), 'test.jpg'),
        'api_key': 'clave_api_falsa',
        'cse_id': 'id_cse_falso'
    }

    # Enviar la petición POST
    response = client.post('/api/process-image', data=data, content_type='multipart/form-data')

    # Verificar la respuesta
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['extracted_text'] == 'Texto de prueba'
    assert len(json_data['search_results']) == 1
    assert json_data['search_results'][0]['title'] == 'Resultado de Búsqueda'

def test_process_image_no_file(client):
    """Prueba que el endpoint devuelve un error si no se envía ningún archivo."""
    data = {
        'api_key': 'clave_api_falsa',
        'cse_id': 'id_cse_falso'
    }
    response = client.post('/api/process-image', data=data, content_type='multipart/form-data')
    assert response.status_code == 400
    json_data = response.get_json()
    assert 'No se encontró el archivo de imagen' in json_data['error']

def test_process_image_no_credentials(client):
    """Prueba que el endpoint devuelve un error si faltan las credenciales."""
    data = {
        'image': (io.BytesIO(b"contenido de imagen falso"), 'test.jpg'),
    }
    response = client.post('/api/process-image', data=data, content_type='multipart/form-data')
    assert response.status_code == 400
    json_data = response.get_json()
    assert 'La clave de API y el ID de CSE son obligatorios' in json_data['error']
