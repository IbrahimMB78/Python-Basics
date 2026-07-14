from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    if request.method == "POST":
        city = request.form["city"]
        api_key = "c88e4320a93e9de84c9dfa9008cbc508"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        condition = data["weather"][0]["main"]

        if condition == "Rain":
            bg = "rain,nature"
        elif condition == "Clear":
            bg = "sunshine,mountains"
        elif condition == "clouds":
            bg = "clouds,landscape"
        else:
            bg = "nature,landscape"
        
        weather = {
            "city" : data["name"],
            "temp" : data["main"]["temp"],
            "condition" : data["weather"][0]["description"],
            "humidity" : data["main"]["humidity"],
            "feels_like": data["main"]["feels_like"],
            "bg": bg
        }  

    return render_template("home.html", weather=weather)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__=="__main__":
    app.run(debug=True)
 