import requests
import json
from typing import Dict, List, Optional

class APIClient:
    """Client for fetching restaurant data from external API"""
    
    def __init__(self):
        self.base_url = "https://95znuxza6l.execute-api.us-west-2.amazonaws.com/prod/api/data"
        self.timeout = 30
        self.max_retries = 3
    
    def fetch_restaurant_data(self) -> Optional[Dict]:
        """
        Fetch restaurant data from the external API
        Returns: Dictionary containing restaurant data or None if failed
        """
        for attempt in range(self.max_retries):
            try:
                response = requests.get(self.base_url, timeout=self.timeout)
                response.raise_for_status()
                
                # Parse JSON response
                data = response.json()
                return data
                
            except requests.exceptions.Timeout:
                if attempt < self.max_retries - 1:
                    continue
                return self._handle_error("Request timeout - API is taking too long to respond")
                
            except requests.exceptions.ConnectionError:
                if attempt < self.max_retries - 1:
                    continue
                return self._handle_error("Connection error - Unable to reach the API")
                
            except requests.exceptions.HTTPError as e:
                return self._handle_error(f"HTTP error {e.response.status_code} - API returned an error")
                
            except json.JSONDecodeError:
                return self._handle_error("Invalid response format - API returned malformed data")
                
            except Exception as e:
                return self._handle_error(f"Unexpected error: {str(e)}")
        
        return self._handle_error("Failed to fetch data after multiple attempts")
    
    def _handle_error(self, error_message: str) -> Dict:
        """
        Handle API errors gracefully
        Returns: Error response dictionary
        """
        return {
            "error": True,
            "message": error_message,
            "restaurants": [],
            "data": []
        }

# Create a global instance for use throughout the application
api_client = APIClient()