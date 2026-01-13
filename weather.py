import requests

api_key = "e5cd267359d9719933d4f853f57c95a6"
city = input("Enter city name: ").strip()
city = f"{city},IN"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]

    print(f"\nWeather in {city}")
    print(f"Temperature: {temp}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {condition}")
else:
    print("API Error:")
    print(response.status_code)
    print(response.text)
