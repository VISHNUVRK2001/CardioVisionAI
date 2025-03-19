import requests
import logging
import json
from urllib.parse import urlencode

# Configure logging
logger = logging.getLogger(__name__)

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
    try:
        # Convert input to float
        lat = float(latitude)
        lon = float(longitude)
        
        # Use Overpass API to query for hospitals
        overpass_url = "https://overpass-api.de/api/interpreter"
        
        # Query to find hospitals within the radius
        overpass_query = f"""
        [out:json];
        node["amenity"="hospital"](around:{radius},{lat},{lon});
        out body;
        """
        
        response = requests.post(overpass_url, data={"data": overpass_query})
        
        if response.status_code != 200:
            logger.error(f"Error from Overpass API: {response.status_code} - {response.text}")
            return []
        
        data = response.json()
        
        hospitals = []
        for element in data.get('elements', []):
            if element.get('type') == 'node':
                hospital = {
                    'id': element.get('id'),
                    'name': element.get('tags', {}).get('name', 'Unknown Hospital'),
                    'lat': element.get('lat'),
                    'lon': element.get('lon'),
                    'address': _format_address(element.get('tags', {})),
                    'phone': element.get('tags', {}).get('phone', 'N/A'),
                    'emergency': element.get('tags', {}).get('emergency', 'unknown')
                }
                hospitals.append(hospital)
        
        # If no hospitals found via Overpass, fallback to Nominatim
        if not hospitals:
            hospitals = _fallback_nominatim_search(lat, lon)
            
        return hospitals
    
    except Exception as e:
        logger.error(f"Error fetching hospitals: {e}")
        return []

def _format_address(tags):
    """Format the address from OSM tags"""
    address_parts = []
    
    # Add building name/number if available
    if 'addr:housenumber' in tags:
        address_parts.append(tags['addr:housenumber'])
        
    # Add street
    if 'addr:street' in tags:
        address_parts.append(tags['addr:street'])
    
    # Add city/town
    if 'addr:city' in tags:
        address_parts.append(tags['addr:city'])
    elif 'addr:town' in tags:
        address_parts.append(tags['addr:town'])
    
    # Add postal code
    if 'addr:postcode' in tags:
        address_parts.append(tags['addr:postcode'])
    
    # If no structured address, use the 'address' tag if available
    if not address_parts and 'address' in tags:
        return tags['address']
    
    # If no address information found
    if not address_parts:
        return 'Address not available'
    
    return ', '.join(address_parts)

def _fallback_nominatim_search(lat, lon):
    """Fallback to Nominatim search if Overpass returns no results"""
    try:
        # Nominatim API for reverse geocoding
        nominatim_url = "https://nominatim.openstreetmap.org/search"
        
        params = {
            'q': 'hospital',
            'format': 'json',
            'lat': lat,
            'lon': lon,
            'addressdetails': 1,
            'limit': 10
        }
        
        headers = {
            'User-Agent': 'CardioVisionAI/1.0'  # Required by Nominatim
        }
        
        url = f"{nominatim_url}?{urlencode(params)}"
        response = requests.get(url, headers=headers)
        
        if response.status_code != 200:
            logger.error(f"Error from Nominatim API: {response.status_code} - {response.text}")
            return []
        
        data = response.json()
        
        hospitals = []
        for place in data:
            if 'hospital' in place.get('display_name', '').lower():
                hospital = {
                    'id': place.get('place_id'),
                    'name': place.get('name', place.get('display_name').split(',')[0]),
                    'lat': place.get('lat'),
                    'lon': place.get('lon'),
                    'address': place.get('display_name'),
                    'phone': 'N/A',
                    'emergency': 'unknown'
                }
                hospitals.append(hospital)
        
        return hospitals
    
    except Exception as e:
        logger.error(f"Error in Nominatim fallback: {e}")
        return []
