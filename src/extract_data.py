import requests
import json
from pathlib import Path

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')     

API_KEY='44573ac9e53736c9b0534359c0cfc217'

url = f'https://api.openweathermap.org/data/2.5/weather?q=RIo de janeiro,BR&units=metric&appid={API_KEY}'

def extract_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Check if the request was successful
        data = response.json()
        
        # Save the data to a JSON file
        output_path = Path('data/raw/weather_data.json')
        output_path.parent.mkdir(parents=True, exist_ok=True)  # Create directories if they don't exist
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=4)
        
        logging.info('Data extracted and saved successfully.')
    except requests.exceptions.RequestException as e:
        logging.error(f'Error fetching data: {e}')
    except Exception as e:
        logging.error(f'An error occurred: {e}')    
if __name__ == "__main__":
    extract_data(url)
