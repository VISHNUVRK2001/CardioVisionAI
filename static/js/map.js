// Map initialization and functionality for hospital locator

// Initialize map when the DOM is fully loaded
document.addEventListener('DOMContentLoaded', function() {
    // Check if map container exists
    const mapContainer = document.getElementById('map');
    if (!mapContainer) return;
    
    // Initialize the map
    initializeMap();
});

// Initialize the map with user's current location
function initializeMap() {
    // Initial map center (default to a central location if geolocation fails)
    let initialLat = 40.7128;
    let initialLng = -74.0060;
    
    // Create the map with initial view
    const map = L.map('map').setView([initialLat, initialLng], 13);
    
    // Add OpenStreetMap tiles
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
        maxZoom: 19,
    }).addTo(map);
    
    // Try to get user's current location
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            function(position) {
                // Success callback - user allowed location access
                const userLat = position.coords.latitude;
                const userLng = position.coords.longitude;
                
                // Update map view to user's location
                map.setView([userLat, userLng], 13);
                
                // Add marker for user's location
                const userIcon = L.divIcon({
                    html: '<div class="user-location-marker"></div>',
                    className: 'user-location-icon',
                    iconSize: [20, 20]
                });
                
                L.marker([userLat, userLng], {icon: userIcon})
                    .addTo(map)
                    .bindPopup('Your Location')
                    .openPopup();
                
                // Fetch nearby hospitals based on user's location
                fetchNearbyHospitals(map, userLat, userLng);
            },
            function(error) {
                // Error callback - user denied location or other error
                console.error('Error getting location:', error.message);
                
                // Use default location and still show hospitals
                fetchNearbyHospitals(map, initialLat, initialLng);
                
                // Notify user
                showLocationError(error);
            }
        );
    } else {
        // Geolocation not supported
        console.error('Geolocation is not supported by this browser');
        
        // Use default location and still show hospitals
        fetchNearbyHospitals(map, initialLat, initialLng);
        
        // Show error message
        const errorMsg = document.createElement('div');
        errorMsg.className = 'alert alert-warning mt-3';
        errorMsg.textContent = 'Geolocation is not supported by your browser. Showing default location.';
        mapContainer.parentNode.insertBefore(errorMsg, mapContainer.nextSibling);
    }
}

// Fetch nearby hospitals and display them on the map
function fetchNearbyHospitals(map, lat, lng) {
    // Add loading indicator
    const loadingIndicator = document.createElement('div');
    loadingIndicator.className = 'alert alert-info mt-3';
    loadingIndicator.id = 'loading-hospitals';
    loadingIndicator.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Loading nearby hospitals...';
    
    const mapContainer = document.getElementById('map');
    mapContainer.parentNode.insertBefore(loadingIndicator, mapContainer.nextSibling);
    
    // Make an AJAX request to the server to get hospitals
    fetch(`/home?lat=${lat}&lng=${lng}`)
        .then(response => {
            // Remove loading indicator
            const loadingElem = document.getElementById('loading-hospitals');
            if (loadingElem) loadingElem.remove();
            
            // If response is HTML (whole page), we need to extract hospital data from the page
            // This happens when the server responds with a full page instead of JSON data
            if (response.headers.get('content-type').includes('text/html')) {
                return response.text().then(html => {
                    // Try to extract hospital data from the page
                    // This assumes there's a global variable or data attribute with hospital data
                    const hospitals = extractHospitalsFromHTML(html);
                    displayHospitalsOnMap(map, hospitals);
                });
            }
            
            // If response is JSON
            return response.json().then(data => {
                displayHospitalsOnMap(map, data.hospitals);
            });
        })
        .catch(error => {
            console.error('Error fetching hospitals:', error);
            
            // Remove loading indicator
            const loadingElem = document.getElementById('loading-hospitals');
            if (loadingElem) loadingElem.remove();
            
            // Show error message
            const errorMsg = document.createElement('div');
            errorMsg.className = 'alert alert-danger mt-3';
            errorMsg.textContent = 'Error loading hospital data. Please try again later.';
            mapContainer.parentNode.insertBefore(errorMsg, mapContainer.nextSibling);
        });
}

// Extract hospital data from HTML response
function extractHospitalsFromHTML(html) {
    // Create a temporary element to parse the HTML
    const parser = new DOMParser();
    const doc = parser.parseFromString(html, 'text/html');
    
    // Look for hospital data in data attribute or script tag
    const hospitals = [];
    
    // Method 1: Try to find hospitals in a data attribute
    const hospitalElements = doc.querySelectorAll('[data-hospital]');
    hospitalElements.forEach(el => {
        try {
            const hospital = JSON.parse(el.dataset.hospital);
            hospitals.push(hospital);
        } catch (e) {
            console.error('Error parsing hospital data:', e);
        }
    });
    
    // Method 2: Look for a script tag that might contain hospital data
    if (hospitals.length === 0) {
        const scriptTags = doc.querySelectorAll('script');
        for (const script of scriptTags) {
            const content = script.textContent;
            if (content.includes('hospitals') || content.includes('hospital')) {
                try {
                    // Try to extract a JavaScript array or object
                    const match = content.match(/hospitals\s*=\s*(\[.*?\]);/s);
                    if (match && match[1]) {
                        const extracted = eval('(' + match[1] + ')'); // Note: eval is generally not recommended
                        if (Array.isArray(extracted)) {
                            return extracted;
                        }
                    }
                } catch (e) {
                    console.error('Error extracting hospitals from script:', e);
                }
            }
        }
    }
    
    return hospitals;
}

// Display hospitals on the map and in the list
function displayHospitalsOnMap(map, hospitals) {
    if (!hospitals || hospitals.length === 0) {
        console.warn('No hospitals found');
        
        // Show message
        const message = document.createElement('div');
        message.className = 'alert alert-info mt-3';
        message.textContent = 'No hospitals found in this area. Try zooming out or searching in a different location.';
        
        const mapContainer = document.getElementById('map');
        mapContainer.parentNode.insertBefore(message, mapContainer.nextSibling);
        
        return;
    }
    
    // Create a marker for each hospital
    const hospitalIcon = L.icon({
        iconUrl: 'https://cdn.jsdelivr.net/npm/leaflet@1.7.1/dist/images/marker-icon.png',
        iconSize: [25, 41],
        iconAnchor: [12, 41],
        popupAnchor: [1, -34],
        shadowUrl: 'https://cdn.jsdelivr.net/npm/leaflet@1.7.1/dist/images/marker-shadow.png',
        shadowSize: [41, 41]
    });
    
    // Create bounds to fit all markers
    const bounds = L.latLngBounds();
    
    // Add markers and popups for each hospital
    hospitals.forEach(hospital => {
        // Skip if no coordinates
        if (!hospital.lat || !hospital.lon) return;
        
        const lat = parseFloat(hospital.lat);
        const lng = parseFloat(hospital.lon);
        
        // Add marker
        const marker = L.marker([lat, lng], {icon: hospitalIcon})
            .addTo(map)
            .bindPopup(`
                <strong>${hospital.name}</strong><br>
                ${hospital.address || 'Address not available'}<br>
                ${hospital.phone ? 'Phone: ' + hospital.phone : ''}
                ${hospital.emergency === 'yes' ? '<br><span class="text-danger">Emergency services available</span>' : ''}
            `);
        
        // Extend bounds to include this marker
        bounds.extend([lat, lng]);
    });
    
    // Fit map to bounds of all markers if there are any
    if (bounds.isValid()) {
        map.fitBounds(bounds, {
            padding: [50, 50],
            maxZoom: 15
        });
    }
    
    // Also update the list of hospitals
    updateHospitalList(hospitals);
}

// Update the list of hospitals below the map
function updateHospitalList(hospitals) {
    const listContainer = document.getElementById('hospital-list');
    if (!listContainer) return;
    
    // Clear existing list
    listContainer.innerHTML = '';
    
    // Create a card for each hospital
    hospitals.forEach(hospital => {
        const card = document.createElement('div');
        card.className = 'card hospital-card mb-3';
        
        // For emergency hospitals, add a highlight
        if (hospital.emergency === 'yes') {
            card.classList.add('border-danger');
        }
        
        card.innerHTML = `
            <div class="card-body">
                <h5 class="card-title">${hospital.name}</h5>
                <p class="card-text">
                    ${hospital.address || 'Address not available'}<br>
                    ${hospital.phone ? 'Phone: ' + hospital.phone : ''}
                </p>
                ${hospital.emergency === 'yes' ? 
                    '<div class="badge bg-danger">Emergency Services Available</div>' : ''}
            </div>
        `;
        
        // Add click event to center map on this hospital
        card.addEventListener('click', function() {
            const lat = parseFloat(hospital.lat);
            const lng = parseFloat(hospital.lon);
            const map = window.map; // Assuming map is stored globally
            
            if (map && !isNaN(lat) && !isNaN(lng)) {
                map.setView([lat, lng], 16);
                
                // Find and open popup for this hospital
                map.eachLayer(function(layer) {
                    if (layer instanceof L.Marker) {
                        const position = layer.getLatLng();
                        if (position.lat === lat && position.lng === lng) {
                            layer.openPopup();
                        }
                    }
                });
            }
        });
        
        listContainer.appendChild(card);
    });
}

// Show error message when geolocation fails
function showLocationError(error) {
    let errorMessage = 'Unable to determine your location. ';
    
    switch(error.code) {
        case error.PERMISSION_DENIED:
            errorMessage += 'You denied the request for geolocation.';
            break;
        case error.POSITION_UNAVAILABLE:
            errorMessage += 'Location information is unavailable.';
            break;
        case error.TIMEOUT:
            errorMessage += 'The request to get your location timed out.';
            break;
        case error.UNKNOWN_ERROR:
            errorMessage += 'An unknown error occurred.';
            break;
    }
    
    const mapContainer = document.getElementById('map');
    const errorAlert = document.createElement('div');
    errorAlert.className = 'alert alert-warning mt-3';
    errorAlert.textContent = errorMessage;
    
    mapContainer.parentNode.insertBefore(errorAlert, mapContainer.nextSibling);
}
