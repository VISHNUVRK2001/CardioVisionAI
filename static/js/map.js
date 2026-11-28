// CardioVision AI - Advanced Cardiac Care Hospital Locator Map
// Interactive Leaflet.js mapping with geolocation, search, and cardiac telemetry

let map = null;
let userMarker = null;
let markersLayer = null;
let markersMap = {};
let currentHospitals = [];
let currentUserCoords = { lat: 13.0827, lng: 80.2707 };

document.addEventListener('DOMContentLoaded', function() {
    const mapElement = document.getElementById('map');
    if (!mapElement) return;

    initMap();
    setupControls();
    
    // Automatically try to get user's real location
    requestUserLocation();
});

/**
 * Initialize Leaflet Map
 */
function initMap() {
    // Default initial location
    const initialLat = 13.0827;
    const initialLng = 80.2707;

    map = L.map('map', {
        zoomControl: true,
        scrollWheelZoom: true
    }).setView([initialLat, initialLng], 12);

    // OpenStreetMap Tile Layer
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors | CardioVision.AI',
        maxZoom: 19
    }).addTo(map);

    // Layer group for hospital markers
    markersLayer = L.layerGroup().addTo(map);

    // Click anywhere on map to find hospitals around that point
    map.on('click', function(e) {
        const clickedLat = e.latlng.lat;
        const clickedLng = e.latlng.lng;
        updateUserMarker(clickedLat, clickedLng, 'Selected Location');
        fetchHospitals(clickedLat, clickedLng);
    });

    // Check if initial server-rendered data exists
    if (window.initialHospitalsData && window.initialHospitalsData.length > 0) {
        renderHospitals(window.initialHospitalsData);
    }
}

/**
 * Request real geolocation from browser or fallback to IP lookup
 */
function requestUserLocation() {
    updateStatus('Detecting your location...', true);

    const btnText = document.getElementById('detect-btn-text');
    const detectIcon = document.getElementById('detect-icon');
    if (detectIcon) detectIcon.className = 'fas fa-spinner fa-spin me-1';
    if (btnText) btnText.textContent = 'Locating...';

    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            function(position) {
                // Success Callback
                const lat = position.coords.latitude;
                const lng = position.coords.longitude;
                currentUserCoords = { lat, lng };

                if (detectIcon) detectIcon.className = 'fas fa-crosshairs me-1';
                if (btnText) btnText.textContent = 'Detect My Location';

                updateUserMarker(lat, lng, 'Your Real Location');
                map.setView([lat, lng], 13);
                fetchHospitals(lat, lng);
            },
            function(error) {
                console.warn('Browser geolocation denied or timed out. Trying IP lookup:', error.message);
                fallbackIPLocation();
            },
            {
                enableHighAccuracy: true,
                timeout: 8000,
                maximumAge: 60000
            }
        );
    } else {
        fallbackIPLocation();
    }
}

/**
 * Fallback to IP-based location if GPS is unavailable
 */
function fallbackIPLocation() {
    const btnText = document.getElementById('detect-btn-text');
    const detectIcon = document.getElementById('detect-icon');
    if (detectIcon) detectIcon.className = 'fas fa-crosshairs me-1';
    if (btnText) btnText.textContent = 'Detect My Location';

    fetch('https://ipapi.co/json/')
        .then(res => res.json())
        .then(data => {
            if (data && data.latitude && data.longitude) {
                const lat = parseFloat(data.latitude);
                const lng = parseFloat(data.longitude);
                currentUserCoords = { lat, lng };
                updateUserMarker(lat, lng, `Approx. Location: ${data.city || 'Your Area'}`);
                map.setView([lat, lng], 12);
                fetchHospitals(lat, lng);
            } else {
                fetchHospitals(currentUserCoords.lat, currentUserCoords.lng);
            }
        })
        .catch(err => {
            console.warn('IP location service unavailable:', err);
            updateUserMarker(currentUserCoords.lat, currentUserCoords.lng, 'Default Location');
            fetchHospitals(currentUserCoords.lat, currentUserCoords.lng);
        });
}

/**
 * Update the user marker on map with pulsing animation
 */
function updateUserMarker(lat, lng, title) {
    if (userMarker) {
        userMarker.setLatLng([lat, lng]);
        userMarker.getPopup().setContent(`<strong><i class="fas fa-street-view text-info me-1"></i>${title}</strong><br><small>Lat: ${lat.toFixed(4)}, Lon: ${lng.toFixed(4)}</small>`);
    } else {
        const userIcon = L.divIcon({
            html: '<div class="user-location-pin"></div>',
            className: 'user-pin-wrapper',
            iconSize: [22, 22],
            iconAnchor: [11, 11]
        });

        userMarker = L.marker([lat, lng], { icon: userIcon, zIndexOffset: 1000 }).addTo(map);
        userMarker.bindPopup(`<strong><i class="fas fa-street-view text-info me-1"></i>${title}</strong><br><small>Lat: ${lat.toFixed(4)}, Lon: ${lng.toFixed(4)}</small>`);
    }
}

/**
 * Fetch cardiac hospitals from backend API
 */
function fetchHospitals(lat, lng, searchQuery = null) {
    updateStatus('Finding nearby cardiac care hospitals & Cath Labs...', true);

    const radiusSelect = document.getElementById('radius-select');
    const radius = radiusSelect ? radiusSelect.value : 10000;

    let url = `/api/hospitals?radius=${radius}`;
    if (searchQuery) {
        url += `&q=${encodeURIComponent(searchQuery)}`;
    } else if (lat && lng) {
        url += `&lat=${lat}&lng=${lng}`;
    }

    fetch(url)
        .then(res => {
            if (!res.ok) throw new Error(`HTTP Error ${res.status}`);
            return res.json();
        })
        .then(data => {
            if (data.status === 'success' && data.hospitals) {
                currentHospitals = data.hospitals;

                if (data.latitude && data.longitude) {
                    currentUserCoords = { lat: data.latitude, lng: data.longitude };
                    updateUserMarker(data.latitude, data.longitude, data.location_name || 'Searched Location');
                }

                updateStatus(`Found ${data.count} cardiac facilities near ${data.city || 'your area'}`);
                renderHospitals(currentHospitals);
            } else {
                updateStatus('No hospitals found. Try searching for a larger city or area.');
            }
        })
        .catch(err => {
            console.error('Hospital fetch error:', err);
            updateStatus('Displaying offline cardiac care emergency centers.');
            if (window.initialHospitalsData) {
                renderHospitals(window.initialHospitalsData);
            }
        });
}

/**
 * Render hospital markers on map and update the list below
 */
function renderHospitals(hospitals) {
    if (!markersLayer) return;

    markersLayer.clearLayers();
    markersMap = {};

    const listContainer = document.getElementById('hospital-list');
    const countBadge = document.getElementById('hospital-count-badge');
    if (countBadge) countBadge.textContent = `${hospitals.length} Hospitals`;

    if (!hospitals || hospitals.length === 0) {
        if (listContainer) {
            listContainer.innerHTML = `
                <div class="alert alert-warning">
                    <i class="fas fa-exclamation-triangle me-2"></i> No cardiac hospitals found in this range. Try increasing the search radius or searching by city name.
                </div>
            `;
        }
        return;
    }

    // Map bounds to frame all markers
    const bounds = L.latLngBounds();
    if (currentUserCoords.lat && currentUserCoords.lng) {
        bounds.extend([currentUserCoords.lat, currentUserCoords.lng]);
    }

    if (listContainer) listContainer.innerHTML = '';

    hospitals.forEach((h, index) => {
        const hLat = parseFloat(h.lat);
        const hLon = parseFloat(h.lon);
        if (isNaN(hLat) || isNaN(hLon)) return;

        // Custom Cardiac Marker Icon
        const cardiacIcon = L.divIcon({
            html: `<div class="cardiac-hospital-pin"><i class="fas fa-heart"></i></div>`,
            className: 'cardiac-pin-wrapper',
            iconSize: [32, 32],
            iconAnchor: [16, 16],
            popupAnchor: [0, -18]
        });

        const popupContent = `
            <div class="cardiac-popup-inner p-2" style="min-width: 240px;">
                <div class="d-flex justify-content-between align-items-center mb-1">
                    <strong class="text-light fs-6"><i class="fas fa-heart text-danger me-1"></i>${h.name}</strong>
                </div>
                <div class="badge bg-danger mb-2">${h.specialty || 'Cardiac Care Unit'}</div>
                <p class="small text-muted mb-1"><i class="fas fa-map-marker-alt text-info me-1"></i>${h.address || 'Address not listed'}</p>
                <p class="small text-muted mb-2"><i class="fas fa-phone-alt text-success me-1"></i>${h.phone || '24/7 Emergency Line'}</p>
                <div class="d-flex justify-content-between align-items-center pt-2 border-top border-secondary">
                    <span class="badge bg-primary">${h.distance_km} km away</span>
                    <a href="${h.directions_url}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-danger py-1 px-2">
                        <i class="fas fa-directions me-1"></i> Directions
                    </a>
                </div>
            </div>
        `;

        const marker = L.marker([hLat, hLon], { icon: cardiacIcon })
            .addTo(markersLayer)
            .bindPopup(popupContent, { className: 'cardiac-popup' });

        markersMap[h.id] = marker;
        bounds.extend([hLat, hLon]);

        // Build list card
        if (listContainer) {
            const card = document.createElement('div');
            card.className = 'card hospital-card mb-3 p-2';
            card.setAttribute('data-id', h.id);

            const servicesHtml = (h.services || []).map(s => `
                <span class="service-tag ${s.includes('Cath Lab') || s.includes('Angioplasty') ? 'cath-lab' : ''}">
                    <i class="fas fa-check-circle me-1"></i>${s}
                </span>
            `).join('');

            card.innerHTML = `
                <div class="card-body">
                    <div class="d-flex justify-content-between align-items-start mb-2">
                        <div>
                            <h5 class="card-title text-light mb-1">
                                <i class="fas fa-heart text-danger me-2"></i>${h.name}
                            </h5>
                            <p class="text-info small mb-1">
                                <i class="fas fa-stethoscope me-1"></i>${h.specialty || 'Comprehensive Cardiac Care'}
                            </p>
                        </div>
                        <div class="text-end">
                            <span class="badge bg-primary fs-6">${h.distance_km} km away</span>
                            ${h.emergency === 'yes' ? '<div class="badge bg-danger d-block mt-1"><i class="fas fa-bolt me-1"></i>24/7 Emergency</div>' : ''}
                        </div>
                    </div>

                    <p class="card-text text-muted small mb-2">
                        <i class="fas fa-map-pin me-1 text-danger"></i>${h.address}<br>
                        <i class="fas fa-phone-alt me-1 text-success"></i>${h.phone}
                    </p>

                    <div class="mb-3">
                        ${servicesHtml}
                    </div>

                    <div class="d-flex gap-2">
                        <button class="btn btn-sm btn-outline-info btn-view-map" data-id="${h.id}" data-lat="${hLat}" data-lon="${hLon}">
                            <i class="fas fa-map-marked-alt me-1"></i> View on Map
                        </button>
                        <a href="${h.directions_url}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-danger">
                            <i class="fas fa-directions me-1"></i> Get Directions
                        </a>
                        ${h.phone && !h.phone.includes('Emergency: 108') ? `
                            <a href="tel:${h.phone}" class="btn btn-sm btn-outline-success">
                                <i class="fas fa-phone-alt me-1"></i> Call
                            </a>
                        ` : ''}
                    </div>
                </div>
            `;

            // Card click behavior
            card.addEventListener('click', function(e) {
                if (e.target.tagName.toLowerCase() === 'a') return;
                focusHospital(h.id, hLat, hLon);
            });

            const viewMapBtn = card.querySelector('.btn-view-map');
            if (viewMapBtn) {
                viewMapBtn.addEventListener('click', function(e) {
                    e.stopPropagation();
                    focusHospital(h.id, hLat, hLon);
                });
            }

            listContainer.appendChild(card);
        }
    });

    // Fit map bounds smoothly
    if (bounds.isValid()) {
        map.fitBounds(bounds, { padding: [50, 50], maxZoom: 14 });
    }
}

/**
 * Focus hospital marker, open popup, and smoothly scroll to map
 */
function focusHospital(id, lat, lon) {
    if (!map) return;

    map.flyTo([lat, lon], 16, { duration: 1.2 });

    const marker = markersMap[id];
    if (marker) {
        setTimeout(() => {
            marker.openPopup();
        }, 800);
    }

    // Highlight card in list
    document.querySelectorAll('.hospital-card').forEach(el => el.classList.remove('active-hospital'));
    const targetCard = document.querySelector(`.hospital-card[data-id="${id}"]`);
    if (targetCard) {
        targetCard.classList.add('active-hospital');
    }

    // Smooth scroll to map if on mobile
    if (window.innerWidth < 768) {
        const mapElem = document.getElementById('map');
        if (mapElem) mapElem.scrollIntoView({ behavior: 'smooth' });
    }
}

/**
 * Set up interactive search, detect, and filter controls
 */
function setupControls() {
    const searchInput = document.getElementById('location-search-input');
    const searchBtn = document.getElementById('btn-search-location');
    const detectBtn = document.getElementById('btn-detect-location');
    const radiusSelect = document.getElementById('radius-select');
    const filterSelect = document.getElementById('filter-select');

    if (searchBtn && searchInput) {
        const executeSearch = () => {
            const query = searchInput.value.trim();
            if (query) {
                fetchHospitals(null, null, query);
            }
        };

        searchBtn.addEventListener('click', executeSearch);
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                e.preventDefault();
                executeSearch();
            }
        });
    }

    if (detectBtn) {
        detectBtn.addEventListener('click', function() {
            requestUserLocation();
        });
    }

    if (radiusSelect) {
        radiusSelect.addEventListener('change', function() {
            fetchHospitals(currentUserCoords.lat, currentUserCoords.lng);
        });
    }

    if (filterSelect) {
        filterSelect.addEventListener('change', function() {
            const val = this.value;
            if (val === 'emergency') {
                const filtered = currentHospitals.filter(h => h.emergency === 'yes');
                renderHospitals(filtered);
            } else if (val === 'specialist') {
                const filtered = currentHospitals.filter(h => h.is_cardiac_specialist);
                renderHospitals(filtered);
            } else {
                renderHospitals(currentHospitals);
            }
        });
    }
}

/**
 * Update the status banner text and spinner
 */
function updateStatus(message, loading = false) {
    const statusText = document.getElementById('status-text');
    const spinner = document.getElementById('status-spinner');
    if (statusText) statusText.innerHTML = `<i class="fas fa-map-marker-alt text-danger me-1"></i> ${message}`;
    if (spinner) {
        if (loading) spinner.classList.remove('d-none');
        else spinner.classList.add('d-none');
    }
}

// Global exposure for inline onclick handlers if needed
window.focusHospital = focusHospital;
