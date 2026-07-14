import requests

def get_weather(city):
    api_key = "c88e4320a93e9de84c9dfa9008cbc508"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()
    return data

def save_history(city):
    with open ("search_history.txt","a") as file:
        file.write(f"{city}\n")

def show_history():
    with open ("search_history.txt","r") as file:
        contents= file.read()
    print(contents)

def main():
    while True:
        print("===WEATHER APP===")
        print("1.Get Weather")
        print("2.Show Search History")
        print("3.Exit")
        choice=input("Enter your choice:")

        if choice == "1":
            city=input("Enter your city:")
            data=get_weather(city)
            save_history(city)
            
            if data['cod'] == 200:
                print(f"City: {data['name']}")
                print(f"Temperature: {data['main']['temp']}°C")
                print(f"Weather: {data['weather'][0]['description']}")
                print(f"Humidity: {data['main']['humidity']}")
                print(f"Feels like: {data['main']['feels_like']}")
            else:
                print(f"Error: {data['message']}")
        elif choice == "2":
            show_history()
        elif choice == "3":
            print("Thank you")  
            break 

main()