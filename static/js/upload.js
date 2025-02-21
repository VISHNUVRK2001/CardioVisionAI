document.addEventListener('DOMContentLoaded', function() {
    // Loading screen
    const loadingOverlay = document.getElementById('loading-overlay');
    const contentSections = document.querySelectorAll('.content-section');

    // Simulate loading time
    setTimeout(() => {
        loadingOverlay.classList.add('fade-out');
        contentSections.forEach((section, index) => {
            setTimeout(() => {
                section.classList.add('visible');
            }, index * 200);
        });
    }, 2000);

    // Elements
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
    const secondaryAnalysis = document.getElementById('secondary-analysis');
    const detailedMetrics = document.getElementById('detailed-metrics');

    // Initialize location services immediately
    let userLocation = null;

    function requestLocationPermission() {
        if ("geolocation" in navigator) {
            navigator.geolocation.getCurrentPosition(
                (position) => {
                    userLocation = {
                        lat: position.coords.latitude,
                        lng: position.coords.longitude
                    };
                    console.log("Location accessed:", userLocation);
                    // Immediately fetch nearby hospitals if we have results
                    if (!resultsDiv.classList.contains('d-none')) {
                        updateHospitalRecommendations();
                    }
                },
                (error) => {
                    console.error("Error accessing location:", error);
                    showError('Please enable location services for hospital recommendations');
                }
            );
        }
    }

    // Request location access on page load
    requestLocationPermission();

    // Sample hospital data - in production, this would come from an API
    const hospitals = [
        {
            name: "City General Hospital",
            coordinates: { lat: 40.7128, lng: -74.0060 },
            specialty: "Cardiology Center",
            phone: "(555) 123-4567",
            distance: null
        },
        {
            name: "Heart & Vascular Institute",
            coordinates: { lat: 40.7589, lng: -73.9851 },
            specialty: "Interventional Cardiology",
            phone: "(555) 234-5678",
            distance: null
        },
        {
            name: "Medical Center West",
            coordinates: { lat: 40.7549, lng: -73.9840 },
            specialty: "Cardiac Care Unit",
            phone: "(555) 345-6789",
            distance: null
        }
    ];

    function calculateDistance(lat1, lon1, lat2, lon2) {
        const R = 6371;
        const dLat = (lat2 - lat1) * Math.PI / 180;
        const dLon = (lon2 - lon1) * Math.PI / 180;
        const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
                Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
                Math.sin(dLon/2) * Math.sin(dLon/2);
        const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
        return R * c;
    }

    function updateHospitalRecommendations() {
        if (!userLocation) {
            requestLocationPermission();
            return;
        }

        let sortedHospitals = [...hospitals];

        // Calculate distances
        sortedHospitals.forEach(hospital => {
            hospital.distance = calculateDistance(
                userLocation.lat,
                userLocation.lng,
                hospital.coordinates.lat,
                hospital.coordinates.lng
            );
        });

        // Sort by distance
        sortedHospitals.sort((a, b) => a.distance - b.distance);

        // Update UI
        hospitalList.innerHTML = '';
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
        // Primary Analysis
        confidenceBar.style.width = `${result.primary_analysis.confidence * 100}%`;
        confidenceBar.textContent = `${Math.round(result.primary_analysis.confidence * 100)}%`;

        // Detected Issues
        detectedIssues.innerHTML = '';
        result.primary_analysis.locations.forEach(location => {
            detectedIssues.innerHTML += `
                <li class="list-group-item">
                    <i class="bi bi-exclamation-triangle text-warning"></i>
                    ${location} - ${result.primary_analysis.severity} blockage
                </li>`;
        });

        // Secondary Analysis
        secondaryAnalysis.innerHTML = `
            <div class="card mb-3">
                <div class="card-body">
                    <h6 class="card-title">Vessel Health</h6>
                    <p class="mb-2">Score: ${result.secondary_analysis.vessel_health.score * 100}%</p>
                    <p class="mb-2">Status: ${result.secondary_analysis.vessel_health.status}</p>
                    <p class="mb-0">Details: ${result.secondary_analysis.vessel_health.details}</p>
                </div>
            </div>
            <div class="card mb-3">
                <div class="card-body">
                    <h6 class="card-title">Blood Flow Analysis</h6>
                    <p class="mb-2">Score: ${result.secondary_analysis.blood_flow.score * 100}%</p>
                    <p class="mb-2">Status: ${result.secondary_analysis.blood_flow.status}</p>
                    <p class="mb-0">Details: ${result.secondary_analysis.blood_flow.details}</p>
                </div>
            </div>`;

        // Detailed Metrics
        detailedMetrics.innerHTML = `
            <div class="card">
                <div class="card-body">
                    <h6 class="card-title">Detailed Measurements</h6>
                    <ul class="list-unstyled mb-0">
                        <li class="mb-2">Stenosis: ${result.detailed_metrics.stenosis_percentage}</li>
                        <li class="mb-2">Calcification: ${result.detailed_metrics.calcification_score}</li>
                        <li class="mb-2">Vessel Diameter: ${result.detailed_metrics.vessel_diameter}</li>
                        <li>Contrast Flow: ${result.detailed_metrics.contrast_flow_rate}</li>
                    </ul>
                </div>
            </div>`;

        // Recommendations
        recommendations.innerHTML = '';
        result.recommendations.forEach(rec => {
            recommendations.innerHTML += `
                <li class="list-group-item">
                    <i class="bi bi-check-circle text-success"></i>
                    ${rec}
                </li>`;
        });

        resultsDiv.classList.remove('d-none');
        updateHospitalRecommendations();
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