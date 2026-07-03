import requests

api_key = "Enter API key"
city = input("Enter your city name: ")
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)
data = response.json()
print(data)

if data['cod'] == 200:    
    print(f"City: {data['name']}")
    print(f"Temperature: {data['main']['temp']}°C")
    print(f"Weather: {data['weather'][0]['description']}")
    print(f"Humidity: {data['main']['humidity']}")
    print(f"Wind speed: {data['wind']['speed']}")
    print(f"Feels like: {data['main']['feels_like']}")
else:
    print(f"Error: {data['message']}")