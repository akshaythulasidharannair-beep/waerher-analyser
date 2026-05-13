import requests
API_KEY = "9902fd3f541fac96e258939a154794de"
def get_weather(city="london"):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    print(list(response))
    if response.status_code == 200:

        data = response.json()
        print (data)

        return {
            "city": city,
            "temperature": data["main"]["temp"],
            "condition": data["weather"][0]["main"]
        }

    return None
