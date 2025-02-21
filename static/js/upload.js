document.addEventListener('DOMContentLoaded', function() {
    const uploadZone = document.getElementById('upload-zone');
    const fileInput = document.getElementById('file-input');
    const previewContainer = document.getElementById('preview-container');
    const imagePreview = document.getElementById('image-preview');
    const analyzeBtn = document.getElementById('analyze-btn');
    const loadingDiv = document.getElementById('loading');
    const resultsDiv = document.getElementById('results');
    const errorMessage = document.getElementById('error-message');
    const confidenceBar = document.getElementById('confidence-bar');
    const detectedIssues = document.getElementById('detected-issues');
    const recommendations = document.getElementById('recommendations');

    // Drag and drop handlers
    uploadZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadZone.classList.add('drag-over');
    });

    uploadZone.addEventListener('dragleave', () => {
        uploadZone.classList.remove('drag-over');
    });

    uploadZone.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadZone.classList.remove('drag-over');
        handleFile(e.dataTransfer.files[0]);
    });

    uploadZone.addEventListener('click', () => {
        fileInput.click();
    });

    fileInput.addEventListener('change', (e) => {
        handleFile(e.target.files[0]);
    });

    analyzeBtn.addEventListener('click', analyzeImage);

    function handleFile(file) {
        if (!file || !file.type.startsWith('image/')) {
            showError('Please upload a valid image file.');
            return;
        }

        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreview.src = e.target.result;
            previewContainer.classList.remove('d-none');
            uploadZone.classList.add('d-none');
            resultsDiv.classList.add('d-none');
            errorMessage.classList.add('d-none');
        };
        reader.readAsDataURL(file);
    }

    async function analyzeImage() {
        try {
            const formData = new FormData();
            formData.append('image', fileInput.files[0]);

            loadingDiv.classList.remove('d-none');
            resultsDiv.classList.add('d-none');
            errorMessage.classList.add('d-none');

            const response = await fetch('/predict', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                throw new Error('Analysis failed');
            }

            const result = await response.json();
            displayResults(result);
        } catch (error) {
            showError('An error occurred during analysis. Please try again.');
        } finally {
            loadingDiv.classList.add('d-none');
        }
    }

    function displayResults(result) {
        confidenceBar.style.width = `${result.confidence * 100}%`;
        confidenceBar.textContent = `${Math.round(result.confidence * 100)}%`;

        detectedIssues.innerHTML = '';
        if (result.locations) {
            result.locations.forEach(location => {
                detectedIssues.innerHTML += `
                    <li class="list-group-item">
                        <i class="bi bi-exclamation-triangle text-warning"></i>
                        ${location} - ${result.severity} blockage
                    </li>`;
            });
        }

        recommendations.innerHTML = '';
        if (result.recommendations) {
            result.recommendations.forEach(rec => {
                recommendations.innerHTML += `
                    <li class="list-group-item">
                        <i class="bi bi-check-circle text-success"></i>
                        ${rec}
                    </li>`;
            });
        }

        resultsDiv.classList.remove('d-none');
    }

    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.classList.remove('d-none');
        loadingDiv.classList.add('d-none');
        resultsDiv.classList.add('d-none');
    }
});
