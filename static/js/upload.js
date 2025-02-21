document.addEventListener('DOMContentLoaded', function() {
    // Loading screen
    const loadingOverlay = document.getElementById('loading-overlay');
    const contentSections = document.querySelectorAll('.content-section');

    // Simulate loading time
    setTimeout(() => {
        loadingOverlay.classList.add('fade-out');
        // Animate content sections
        contentSections.forEach((section, index) => {
            setTimeout(() => {
                section.classList.add('visible');
            }, index * 200);
        });
    }, 2000);

    // Existing elements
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
    const hospitalRecommendations = document.getElementById('hospital-recommendations');
    const hospitalList = document.getElementById('hospital-list');

    // Geolocation state
    let userLocation = null;

    // Request geolocation permission
    if ("geolocation" in navigator) {
        navigator.geolocation.getCurrentPosition(
            (position) => {
                userLocation = {
                    lat: position.coords.latitude,
                    lng: position.coords.longitude
                };
                console.log("Location accessed:", userLocation);
            },
            (error) => {
                console.log("Error accessing location:", error);
            }
        );
    }

    // Sample hospital data with coordinates (in real app, this would come from an API)
    const hospitals = [
        {
            name: "City General Hospital",
            coordinates: { lat: 40.7128, lng: -74.0060 }, // New York coordinates
            specialty: "Cardiology Center",
            phone: "(555) 123-4567"
        },
        {
            name: "Heart & Vascular Institute",
            coordinates: { lat: 40.7589, lng: -73.9851 }, // Nearby location
            specialty: "Interventional Cardiology",
            phone: "(555) 234-5678"
        },
        {
            name: "Medical Center West",
            coordinates: { lat: 40.7549, lng: -73.9840 }, // Another nearby location
            specialty: "Cardiac Care Unit",
            phone: "(555) 345-6789"
        }
    ];

    // Calculate distance between two points using Haversine formula
    function calculateDistance(lat1, lon1, lat2, lon2) {
        const R = 6371; // Earth's radius in km
        const dLat = (lat2 - lat1) * Math.PI / 180;
        const dLon = (lon2 - lon1) * Math.PI / 180;
        const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
                Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
                Math.sin(dLon/2) * Math.sin(dLon/2);
        const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
        const distance = R * c;
        return distance;
    }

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
            hospitalRecommendations.classList.add('d-none');
        };
        reader.readAsDataURL(file);
    }

    function showHospitals(confidence) {
        hospitalList.innerHTML = '';
        if (confidence > 0.7) { // Show hospitals for high confidence results
            let sortedHospitals = [...hospitals];

            if (userLocation) {
                // Sort hospitals by distance if we have user's location
                sortedHospitals.forEach(hospital => {
                    hospital.distance = calculateDistance(
                        userLocation.lat,
                        userLocation.lng,
                        hospital.coordinates.lat,
                        hospital.coordinates.lng
                    );
                });

                sortedHospitals.sort((a, b) => a.distance - b.distance);
            }

            sortedHospitals.forEach(hospital => {
                const distanceText = hospital.distance 
                    ? `${hospital.distance.toFixed(1)} km`
                    : "Distance unavailable";

                hospitalList.innerHTML += `
                    <div class="hospital-card card p-3 mb-2">
                        <h6 class="mb-1">${hospital.name}</h6>
                        <p class="mb-1 text-muted small">${distanceText} - ${hospital.specialty}</p>
                        <p class="mb-0 small">
                            <i class="bi bi-telephone"></i> ${hospital.phone}
                        </p>
                    </div>`;
            });
            hospitalRecommendations.classList.remove('d-none');
        }
    }

    async function analyzeImage() {
        try {
            const formData = new FormData();
            formData.append('image', fileInput.files[0]);

            loadingDiv.classList.remove('d-none');
            resultsDiv.classList.add('d-none');
            errorMessage.classList.add('d-none');
            hospitalRecommendations.classList.add('d-none');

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

        showHospitals(result.confidence);
        resultsDiv.classList.remove('d-none');
    }

    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.classList.remove('d-none');
        loadingDiv.classList.add('d-none');
        resultsDiv.classList.add('d-none');
        hospitalRecommendations.classList.add('d-none');
    }

    // Smooth scroll for navigation
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });
});