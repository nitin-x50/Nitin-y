import requests

def get_weather(city):
    # wttr.in is a free text-based weather service. 
    # format=j1 forces it to return clean JSON data.
    url = f"https://wttr.in/{city}?format=j1"
    
    try:
        print(f"\nFetching weather data for {city.capitalize()}...")
        response = requests.get(url)
        
        # Check if the network request was successful
        response.raise_for_status()
        
        # Parse data to JSON
        data = response.json()
        
        # Extract specific weather details from the JSON structure
        current_condition = data['current_condition'][0]
        temp_C = current_condition['temp_C']
        weather_desc = current_condition['weatherDesc'][0]['value']
        humidity = current_condition['humidity']
        wind_speed = current_condition['windspeedKmph']
        
        # Display the formatted weather report
        print("-" * 30)
        print(f"Weather Report for: {city.upper()}")
        print("-" * 30)
        print(f"Condition   : {weather_desc}")
        print(f"Temperature : {temp_C}°C")
        print(f"Humidity    : {humidity}%")
        print(f"Wind Speed  : {wind_speed} Km/h")
        print("-" * 30)

    except requests.exceptions.HTTPError:
        print("Error: City not found. Please check your spelling.")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the internet.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Get user input for the city name
    user_city = input("Enter the name of the city: ").strip()
    
    if user_city:
        get_weather(user_city)
    else:
        print("City name cannot be empty!")
