import requests
from api_keys import api_key
from PIL import Image, ImageTk
import io
from datetime import datetime

def get_coordinates(city):
    url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&appid={api_key}"
    response = requests.get(url)
    data=response.json()
    return(data[0])


def get_weather_current(city):
    latitude=get_coordinates(city)["lat"]
    longitude=get_coordinates(city)["lon"]       
    url=f"https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&appid={api_key}&units=metric"
    return requests.get(url).json()

def get_temperature(city):
    return ("real temperature: "+ str(get_weather_current(city)["main"]["temp"]))
def get_feels_like_temperature(city):
    return ("feels like temperature: "+ str(get_weather_current(city)["main"]["feels_like"]))
def get_humidity(city):
    return ("humidity: " + str(get_weather_current(city)["main"]["humidity"]))
def get_description(city):
    return(get_weather_current(city)["weather"][0]["description"])
def get_icon_code(city):
    return (get_weather_current(city)["weather"][0]["icon"])

def return_weather_icon(code):
    url=f"https://openweathermap.org/img/wn/{code}@2x.png"
    response=requests.get(url)
    image_data = io.BytesIO(response.content)
    image = Image.open(image_data)
    image = image.resize((100,100))
    tk_image = ImageTk.PhotoImage(image)
    return tk_image

def get_weather_data_5days(city):
    latitude=get_coordinates(city)["lat"]
    longitude=get_coordinates(city)["lon"]
    url=f"https://api.openweathermap.org/data/2.5/forecast?lat={latitude}&lon={longitude}&appid={api_key}&units=metric"
    response=(requests.get(url).json())    
    response=(response["list"])
    # This will hold all days' lists
    all_days = []

    # Temp storage for the current day's entries
    current_day_list = []
    current_date = None
    for entry in response:
        date_str=datetime.strptime(entry["dt_txt"],"%Y-%m-%d %H:%M:%S").date()
        if current_date is None:
            current_date=date_str
        if date_str == current_date:
            # Still the same date → append to current list
            current_day_list.append(entry)
        else:
            # Date changed → store finished list and start a new one
            all_days.append(current_day_list)
            current_day_list = [entry]  # new list for new day
            current_date = date_str
    if current_day_list:
        all_days.append(current_day_list)
    
    return all_days


print (get_weather_data_5days("singapore")[5][4])
#print(get_weather_current("singapore"))