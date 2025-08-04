from flask import Flask, request, render_template
from weather import get_current_weather
from waitress import serve

app = Flask(__name__)


@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')


@app.route('/weather')
def get_weather():
    city = request.args.get('city')

    if not bool(city.strip()):
        city = 'Narasaraopet'

    weather_data = get_current_weather(city=city)

    # Handle invalid city
    if weather_data['cod'] != 200:
        return render_template('city_not_found.html')

    title = weather_data['name']
    raw_status = weather_data['weather'][0]['main'].lower()

    # Normalize weather status for CSS
    if raw_status in ['drizzle', 'thunderstorm']:
        status = 'rain'
    elif raw_status not in ['clear', 'clouds', 'rain', 'snow']:
        status = 'clear'
    else:
        status = raw_status

    # Convert to Celsius (since OpenWeather default is in Fahrenheit)
    temp_f = weather_data['main']['temp']
    feels_like_f = weather_data['main']['feels_like']
    temp_c = round((temp_f - 32) * 5 / 9, 1)
    feels_like_c = round((feels_like_f - 32) * 5 / 9, 1)

    return render_template(
        'weather.html',
        title=title,
        status=status,
        temp=temp_c,
        feels_like=feels_like_c
    )


if __name__ == '__main__':
    app.run( host='0.0.0.0', port=5050)
