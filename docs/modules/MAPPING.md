# Hospital Mapping Module Documentation

## Overview

The Mapping module provides geolocation services for finding nearby hospitals. It integrates with OpenStreetMap APIs to fetch and display hospital information based on the user's current location, helping patients find nearby medical facilities quickly.

## File Structure

- **`map_utils.py`**: Contains functions for geolocation and hospital data retrieval
- **`static/js/map.js`**: Client-side JavaScript for map display and interaction

## Dependencies

- **Requests**: For making HTTP requests to mapping APIs
- **JSON**: For parsing API responses
- **Leaflet.js**: JavaScript library for interactive maps (client-side)

## Core Functions

### `get_nearby_hospitals(latitude, longitude, radius=5000)`

```python
def get_nearby_hospitals(latitude, longitude, radius=5000):
    """
    Get nearby hospitals using OpenStreetMap Overpass API
    
    Args:
        latitude: User's latitude
        longitude: User's longitude
        radius: Search radius in meters (default 5000m/5km)
    
    Returns:
        list: List of hospitals with their details
    """
```

- **Purpose**: Retrieves hospitals near a specified location
- **Parameters**:
  - `latitude`: Geographic latitude of the center point
  - `longitude`: Geographic longitude of the center point
  - `radius`: Search radius in meters (default: 5000m)
- **Returns**: List of hospital dictionaries with details
- **Implementation**:
  - Constructs a query for the OpenStreetMap Overpass API
  - Sends request to retrieve hospitals within the radius
  - Parses and formats the response
  - Returns structured hospital data

### `_format_address(tags)`

```python
def _format_address(tags):
    """Format the address from OSM tags"""
```

- **Purpose**: Helper function to format address information
- **Parameters**: `tags` - Dictionary of OpenStreetMap tags containing address components
- **Returns**: Formatted address string
- **Implementation**:
  - Extracts address components from tags
  - Combines them in a readable format
  - Handles missing data gracefully

### `_fallback_nominatim_search(lat, lon)`

```python
def _fallback_nominatim_search(lat, lon):
    """Fallback to Nominatim search if Overpass returns no results"""
```

- **Purpose**: Provides a backup data source for hospital information
- **Parameters**:
  - `lat`: Geographic latitude
  - `lon`: Geographic longitude
- **Returns**: List of hospital dictionaries
- **Implementation**:
  - Uses the OpenStreetMap Nominatim API as a fallback
  - Performs a reverse geocoding query
  - Filters results for healthcare facilities
  - Returns formatted hospital data

## Client-Side Mapping

The `static/js/map.js` file contains JavaScript functions for the interactive map:

### `initializeMap()`

```javascript
function initializeMap() {
```

- **Purpose**: Creates and initializes the Leaflet map
- **Implementation**:
  - Creates a map centered at default coordinates
  - Sets up map tiles from OpenStreetMap
  - Adds zoom controls
  - Requests user location if available

### `fetchNearbyHospitals(map, lat, lng)`

```javascript
function fetchNearbyHospitals(map, lat, lng) {
```

- **Purpose**: Gets nearby hospital data from the server
- **Parameters**:
  - `map`: Leaflet map object
  - `lat`: User's latitude
  - `lng`: User's longitude
- **Implementation**:
  - Makes an AJAX request to the server endpoint
  - Passes location parameters
  - Processes the response
  - Calls functions to display results

### `displayHospitalsOnMap(map, hospitals)`

```javascript
function displayHospitalsOnMap(map, hospitals) {
```

- **Purpose**: Displays hospital markers on the map
- **Parameters**:
  - `map`: Leaflet map object
  - `hospitals`: Array of hospital data objects
- **Implementation**:
  - Creates markers for each hospital
  - Adds popups with hospital information
  - Fits the map bounds to show all markers

### `updateHospitalList(hospitals)`

```javascript
function updateHospitalList(hospitals) {
```

- **Purpose**: Updates the HTML list of nearby hospitals
- **Parameters**: `hospitals` - Array of hospital data objects
- **Implementation**:
  - Generates HTML for each hospital
  - Includes distance and contact information
  - Updates the hospital list container

## Hospital Data Structure

Each hospital is represented as a dictionary/object with the following structure:

```json
{
  "name": "General Hospital",
  "latitude": 40.7128,
  "longitude": -74.0060,
  "address": "123 Main St, Anytown, ST 12345",
  "phone": "+1 (555) 123-4567",
  "website": "http://www.generalhospital.org",
  "emergency": true,
  "specialties": ["Cardiology", "Neurology"],
  "distance": "1.2 km",
  "opening_hours": "24/7"
}
```

Not all fields may be available for every hospital, as the data comes from OpenStreetMap.

## Map Display

The map display includes:

1. **Interactive Map**: Centered on user's location (if available)
2. **Hospital Markers**: Showing the location of each nearby hospital
3. **Popup Information**: Clicking a marker shows hospital details
4. **Hospital List**: Below the map, showing hospitals sorted by distance
5. **Detailed Information**: Each list item includes contact and service information

## Location Services

The module handles location in several ways:

1. **Browser Geolocation**: Requests user location via browser API
2. **Default Location**: Falls back to default coordinates if location access is denied
3. **Manual Selection**: Users can click on the map to search from a different location

## Error Handling

The module includes error handling for various scenarios:

1. **API Failures**: Falls back to alternative data sources
2. **Location Access Denied**: Uses default location
3. **Empty Results**: Provides informative message when no hospitals are found
4. **Network Issues**: Displays appropriate error messages

## Usage Example

```python
# Server-side
# Get hospitals near a location
hospitals = get_nearby_hospitals(40.7128, -74.0060)

# Pass to template
return render_template('home.html', hospitals=hospitals)
```

```javascript
// Client-side
// Initialize map when page loads
document.addEventListener('DOMContentLoaded', function() {
    initializeMap();
});
```

## Future Enhancements

Potential improvements for the mapping module:

1. **Filtering Options**: Allow filtering by hospital type, services, or facilities
2. **Route Planning**: Add directions and route planning to selected hospitals
3. **Advanced Search**: Search for specific medical specialties or services
4. **Real-time Availability**: Show emergency room wait times or bed availability
5. **Integration with Patient Records**: Recommend hospitals based on patient needs