import pytest
from unittest.mock import MagicMock
from app import extract_text_from_image, search_text

@pytest.fixture
def mock_opencv(mocker):
    """
    Simula las funciones de OpenCV.
    """
    mocker.patch("cv2.imread", return_value="mocked_image_data")
    mocker.patch("cv2.cvtColor", return_value="mocked_gray_image_data")

@pytest.fixture
def mock_pytesseract(mocker):
    """
    Simula la función de Pytesseract.
    """
    mocker.patch("pytesseract.image_to_string", return_value="mocked_extracted_text")

@pytest.fixture
def mock_google_search(mocker):
    """
    Simula la API de búsqueda de Google.
    """
    mock_build = MagicMock()
    mock_service = MagicMock()
    mock_cse = MagicMock()
    mock_list = MagicMock()
    mock_execute = MagicMock()

    mock_build.return_value = mock_service
    mock_service.cse.return_value = mock_cse
    mock_cse.list.return_value = mock_list
    mock_list.execute.return_value = {
        "items": [
            {
                "title": "Mocked Search Result",
                "link": "http://mocked.com",
                "snippet": "This is a mocked search result."
            }
        ]
    }

    mocker.patch("app.build", mock_build)

def test_extract_text_from_image(mock_opencv, mock_pytesseract):
    """
    Prueba la función extract_text_from_image.
    """
    result = extract_text_from_image("dummy_path")
    assert result == "mocked_extracted_text"

def test_search_text(mock_google_search):
    """
    Prueba la función search_text.
    """
    results = search_text("dummy_api_key", "dummy_cse_id", "dummy_query")
    assert len(results) == 1
    assert results[0]["title"] == "Mocked Search Result"
