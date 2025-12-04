document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('upload-form');
    const loadingDiv = document.getElementById('loading');
    const resultsContainer = document.getElementById('results-container');
    const extractedTextP = document.getElementById('extracted-text');
    const searchResultsDiv = document.getElementById('search-results');

    form.addEventListener('submit', async (event) => {
        event.preventDefault();

        // Mostrar el indicador de carga y ocultar resultados anteriores
        loadingDiv.classList.remove('hidden');
        resultsContainer.classList.add('hidden');
        extractedTextP.textContent = '';
        searchResultsDiv.innerHTML = '';

        const formData = new FormData(form);

        try {
            const response = await fetch('/api/process-image', {
                method: 'POST',
                body: formData,
            });

            const data = await response.json();

            // Ocultar el indicador de carga
            loadingDiv.classList.add('hidden');
            resultsContainer.classList.remove('hidden');

            if (response.ok) {
                extractedTextP.textContent = data.extracted_text || 'No se pudo extraer texto.';

                if (data.search_results && data.search_results.length > 0) {
                    data.search_results.forEach(item => {
                        const resultItem = document.createElement('div');
                        resultItem.className = 'result-item';

                        const title = document.createElement('h3');
                        const link = document.createElement('a');
                        link.href = item.link;
                        link.textContent = item.title;
                        link.target = '_blank'; // Abrir en una nueva pestaña
                        title.appendChild(link);

                        const snippet = document.createElement('p');
                        snippet.textContent = item.snippet;

                        resultItem.appendChild(title);
                        resultItem.appendChild(snippet);
                        searchResultsDiv.appendChild(resultItem);
                    });
                } else {
                    searchResultsDiv.textContent = 'No se encontraron resultados de búsqueda.';
                }
            } else {
                extractedTextP.textContent = `Error: ${data.error}`;
            }

        } catch (error) {
            // Manejar errores de red u otros problemas
            loadingDiv.classList.add('hidden');
            resultsContainer.classList.remove('hidden');
            extractedTextP.textContent = `Error: ${error.message}`;
        }
    });
});
