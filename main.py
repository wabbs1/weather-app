import tkinter as tk
import api as api
import random
from datetime import datetime
def main():
    root = tk.Tk(className="window")
    root.grid_columnconfigure(0, weight=0)
    title = tk.Label(root, text="Weather App")
    title.grid(row=0,column=1,columnspan=3,padx=(200,100))
    region_prompt_label=tk.Label(root,text="enter a country/region",padx=3,pady=5)
    region_prompt_label.grid(row=0,column=0)
    region_prompt_textbox=tk.Entry(root,width=20)
    region_prompt_textbox.grid(row=1,column=0,sticky="w")
    degree_symbol = "\u00b0"
    def display_data():
        retrieve_weather()
        retrieve_5_day_forecast()

    def retrieve_weather():
        user_input=region_prompt_textbox.get()
        #region_prompt_textbox.delete()
        weather_description_text_label.config(text=api.get_description(user_input))
        temperature_text_label.config(text=api.get_temperature(user_input))
        humidity_text_label.config(text=api.get_humidity(user_input))
        feels_like_temp_text_label.config(text=api.get_feels_like_temperature(user_input))
        time_text_label.config(text=datetime.now().strftime("%H:%M"))
        code=api.get_icon_code(user_input)
        image = api.return_weather_icon(code) 
        icon_canvas.image=image
        icon_canvas.create_image(0,0,anchor="nw",image=image)

    def retrieve_5_day_forecast():
        user_input=region_prompt_textbox.get()
        forecast = api.get_weather_data_5days(user_input)
        #retrieve weather data for 1 day later
        one_day_later = forecast[1]
        expected_humidity_1DL=0
        expected_temp_1DL=0
        expected_feelslike_1DL=0
        for interval in one_day_later:
            expected_humidity_1DL=expected_humidity_1DL+ interval["main"]["humidity"]
            expected_temp_1DL=expected_temp_1DL+interval["main"]["temp"]
            expected_feelslike_1DL=expected_feelslike_1DL+interval["main"]["feels_like"]

        expected_humidity_1DL=round(expected_humidity_1DL/len(one_day_later),2)
        expected_temp_1DL=round(expected_temp_1DL/len(one_day_later),2)
        expected_feelslike_1DL=round(expected_feelslike_1DL/len(one_day_later),2)
        x=random.choice(one_day_later)
        expected_description_1DL=(x)["weather"][0]["description"]
        expected_icon=(x)["weather"][0]["icon"]
        image = api.return_weather_icon(expected_icon)
        OneDL_canvas.delete(image)
        OneDL_canvas.image=image
        OneDL_canvas.create_image(30,30,image=image)
        OneDL_canvas.itemconfig(OneDayLaterDate, text =datetime.strptime(x["dt_txt"],"%Y-%m-%d %H:%M:%S").date())
        OneDL_canvas.itemconfig(OneDayLaterDescription,text=expected_description_1DL)
        OneDL_canvas.itemconfig(OneDayLaterHumidity,text=f"humidity: {expected_humidity_1DL}%")
        OneDL_canvas.itemconfig(OneDayLaterTemp,text=f"temperature: {expected_temp_1DL}{degree_symbol}")
        OneDL_canvas.itemconfig(OneDayLaterFeelsLike,text=f"feels like temperature: {expected_feelslike_1DL}{degree_symbol}")
        # retrieve weather data for 2 days later
        two_days_later = forecast[2]
        expected_humidity_2DL=0
        expected_temp_2DL=0
        expected_feelslike_2DL=0
        expected_description_2DL=""
        for interval in two_days_later:
            expected_humidity_2DL=expected_humidity_2DL+ interval["main"]["humidity"]
            expected_temp_2DL=expected_temp_2DL+interval["main"]["temp"]
            expected_feelslike_2DL=expected_feelslike_2DL+interval["main"]["feels_like"]

        expected_humidity_2DL=round(expected_humidity_2DL/len(two_days_later),2)
        expected_temp_2DL=round(expected_temp_2DL/len(two_days_later),2)
        expected_feelslike_2DL=round(expected_feelslike_2DL/len(two_days_later),2)
        x=random.choice(two_days_later)
        expected_description_2DL=(x)["weather"][0]["description"]
        expected_icon=(x)["weather"][0]["icon"]
        image = api.return_weather_icon(expected_icon)
        TwoDL_canvas.delete(image)
        TwoDL_canvas.image=image
        TwoDL_canvas.create_image(30,30,image=image)
        TwoDL_canvas.itemconfig(TwoDaysLaterDate, text =datetime.strptime(x["dt_txt"],"%Y-%m-%d %H:%M:%S").date())
        TwoDL_canvas.itemconfig(TwoDaysLaterDescription,text=expected_description_2DL)
        TwoDL_canvas.itemconfig(TwoDaysLaterHumidity,text=f"humidity: {expected_humidity_2DL}%")
        TwoDL_canvas.itemconfig(TwoDaysLaterTemp,text=f"temperature: {expected_temp_2DL}{degree_symbol}")
        TwoDL_canvas.itemconfig(TwoDaysLaterFeelsLike,text=f"feels like temperature: {expected_feelslike_2DL}{degree_symbol}")
        #retrieve weather data for 3 days later
        three_days_later = forecast[3]
        expected_humidity_3DL=0
        expected_temp_3DL=0
        expected_feelslike_3DL=0
        expected_description_3DL=""
        for interval in three_days_later:
            expected_humidity_3DL=expected_humidity_3DL+ interval["main"]["humidity"]
            expected_temp_3DL=expected_temp_3DL+interval["main"]["temp"]
            expected_feelslike_3DL=expected_feelslike_3DL+interval["main"]["feels_like"]

        expected_humidity_3DL=round(expected_humidity_3DL/len(three_days_later),2)
        expected_temp_3DL=round(expected_temp_3DL/len(three_days_later),2)
        expected_feelslike_3DL=round(expected_feelslike_3DL/len(three_days_later),2)
        x=random.choice(three_days_later)
        expected_description_3DL=(x)["weather"][0]["description"]
        expected_icon=(x)["weather"][0]["icon"]
        image = api.return_weather_icon(expected_icon)
        ThreeDL_canvas.delete(image)
        ThreeDL_canvas.image=image
        ThreeDL_canvas.create_image(30,30,image=image)
        ThreeDL_canvas.itemconfig(ThreeDaysLaterDate, text =datetime.strptime(x["dt_txt"],"%Y-%m-%d %H:%M:%S").date())
        ThreeDL_canvas.itemconfig(ThreeDaysLaterDescription,text=expected_description_3DL)
        ThreeDL_canvas.itemconfig(ThreeDaysLaterHumidity,text=f"humidity: {expected_humidity_3DL}%")
        ThreeDL_canvas.itemconfig(ThreeDaysLaterTemp,text=f"temperature: {expected_temp_3DL}{degree_symbol}")
        ThreeDL_canvas.itemconfig(ThreeDaysLaterFeelsLike,text=f"feels like temperature: {expected_feelslike_3DL}{degree_symbol}")
        #retrieve weather data for 4 days later
        four_days_later = forecast[4]
        expected_humidity_4DL=0
        expected_temp_4DL=0
        expected_feelslike_4DL=0
        expected_description_4DL=""
        for interval in four_days_later:
            expected_humidity_4DL=expected_humidity_4DL+ interval["main"]["humidity"]
            expected_temp_4DL=expected_temp_4DL+interval["main"]["temp"]
            expected_feelslike_4DL=expected_feelslike_4DL+interval["main"]["feels_like"]
        expected_humidity_4DL=round(expected_humidity_4DL/len(four_days_later),2)
        expected_temp_4DL=round(expected_temp_4DL/len(four_days_later),2)
        expected_feelslike_4DL=round(expected_feelslike_4DL/len(four_days_later),2)
        x=random.choice(four_days_later)
        expected_description_4DL=(x)["weather"][0]["description"]
        expected_icon=(x)["weather"][0]["icon"]
        image = api.return_weather_icon(expected_icon)
        FourDL_canvas.delete(image)
        FourDL_canvas.image=image
        FourDL_canvas.create_image(30,30,image=image)
        FourDL_canvas.itemconfig(FourDaysLaterDate, text =datetime.strptime(x["dt_txt"],"%Y-%m-%d %H:%M:%S").date())
        FourDL_canvas.itemconfig(FourDaysLaterDescription,text=expected_description_4DL)
        FourDL_canvas.itemconfig(FourDaysLaterHumidity,text=f"humidity: {expected_humidity_4DL}%")
        FourDL_canvas.itemconfig(FourDaysLaterTemp,text=f"temperature: {expected_temp_4DL}{degree_symbol}")
        FourDL_canvas.itemconfig(FourDaysLaterFeelsLike,text=f"feels like temperature: {expected_feelslike_4DL}{degree_symbol}")

        five_days_later = forecast[5]
        expected_humidity_5DL=0
        expected_temp_5DL=0
        expected_feelslike_5DL=0
        expected_description_5DL=""
        for interval in five_days_later:
            expected_humidity_5DL=expected_humidity_5DL+ interval["main"]["humidity"]
            expected_temp_5DL=expected_temp_5DL+interval["main"]["temp"]
            expected_feelslike_5DL=expected_feelslike_5DL+interval["main"]["feels_like"]
        expected_humidity_4DL=round(expected_humidity_5DL/len(five_days_later),2)
        expected_temp_5DL=round(expected_temp_5DL/len(five_days_later),2)
        expected_feelslike_5DL=round(expected_feelslike_5DL/len(five_days_later),2)
        x=random.choice(five_days_later)
        expected_description_5DL=(x)["weather"][0]["description"]
        expected_icon=(x)["weather"][0]["icon"]
        image = api.return_weather_icon(expected_icon)
        FiveDL_canvas.delete(image)
        FiveDL_canvas.image=image
        FiveDL_canvas.create_image(30,30,image=image)
        FiveDL_canvas.itemconfig(FiveDaysLaterDate, text =datetime.strptime(x["dt_txt"],"%Y-%m-%d %H:%M:%S").date())
        FiveDL_canvas.itemconfig(FiveDaysLaterDescription,text=expected_description_5DL)
        FiveDL_canvas.itemconfig(FiveDaysLaterHumidity,text=f"humidity: {expected_humidity_5DL}%")
        FiveDL_canvas.itemconfig(FiveDaysLaterTemp,text=f"temperature: {expected_temp_5DL}{degree_symbol}")
        FiveDL_canvas.itemconfig(FiveDaysLaterFeelsLike,text=f"feels like temperature: {expected_feelslike_5DL}{degree_symbol}")

    get_weather_button=tk.Button(root,text="get weather",command=display_data)
    get_weather_button.grid(row=1,column=1,padx=1,sticky="w")

    
    #current weather data
    date_text_label=tk.Label(root,text=datetime.now().date())
    date_text_label.grid(row=1,column=2,padx=(0,0))
    time_text_label=tk.Label(root,text=datetime.now().strftime("%H:%M"))
    time_text_label.grid(row=1,column=3)
    icon_canvas = tk.Canvas(root, width=100, height=100, bg="lightblue", highlightthickness=1, highlightbackground="black")
    icon_canvas.grid(row=2, column=2, columnspan=2, pady=10)

    weather_description_text_label=tk.Label(root,text="weather description")
    weather_description_text_label.grid(row=3,column=2)
    temperature_text_label=tk.Label(root,text="temperature")
    temperature_text_label.grid(row=3,column=3)

    humidity_text_label=tk.Label(root,text="humidity")
    humidity_text_label.grid(row=4,column=2)
    feels_like_temp_text_label=tk.Label(root,text="feels like")
    feels_like_temp_text_label.grid(row=4,column=3)
    
    #5 day forecast data
    OneDL_canvas = tk.Canvas(root,width=500,height=60, bg="lightblue",highlightthickness=1,highlightbackground="black")
    OneDL_canvas.grid(row=5,column=0,columnspan=5,pady=5)
    OneDayLaterDate = OneDL_canvas.create_text(80, 20, text="", anchor="w")
    OneDayLaterDescription = OneDL_canvas.create_text(80, 40, text=" ", anchor="w")
    OneDayLaterHumidity= OneDL_canvas.create_text(240,20,text="")
    OneDayLaterTemp =OneDL_canvas.create_text(240,40,text="")
    OneDayLaterFeelsLike =OneDL_canvas.create_text(400,30,text="")

    TwoDL_canvas = tk.Canvas(root,width=500,height=60, bg="lightblue",highlightthickness=1,highlightbackground="black")
    TwoDL_canvas.grid(row=6,column=0,columnspan=5,pady=5)
    TwoDaysLaterDate = TwoDL_canvas.create_text(80, 20, text="", anchor="w")
    TwoDaysLaterDescription = TwoDL_canvas.create_text(80, 40, text=" ", anchor="w")
    TwoDaysLaterHumidity= TwoDL_canvas.create_text(240,20,text="")
    TwoDaysLaterTemp =TwoDL_canvas.create_text(240,40,text="")
    TwoDaysLaterFeelsLike =TwoDL_canvas.create_text(400,30,text="")

    ThreeDL_canvas = tk.Canvas(root,width=500,height=60, bg="lightblue",highlightthickness=1,highlightbackground="black")
    ThreeDL_canvas.grid(row=7,column=0,columnspan=5,pady=5)
    ThreeDaysLaterDate = ThreeDL_canvas.create_text(80, 20, text="", anchor="w")
    ThreeDaysLaterDescription = ThreeDL_canvas.create_text(80, 40, text=" ", anchor="w")
    ThreeDaysLaterHumidity= ThreeDL_canvas.create_text(240,20,text="")
    ThreeDaysLaterTemp =ThreeDL_canvas.create_text(240,40,text="")
    ThreeDaysLaterFeelsLike =ThreeDL_canvas.create_text(400,30,text="")

    FourDL_canvas = tk.Canvas(root,width=500,height=60, bg="lightblue",highlightthickness=1,highlightbackground="black")
    FourDL_canvas.grid(row=8,column=0,columnspan=5,pady=5)
    FourDaysLaterDate = FourDL_canvas.create_text(80, 20, text="", anchor="w")
    FourDaysLaterDescription = FourDL_canvas.create_text(80, 40, text=" ", anchor="w")
    FourDaysLaterHumidity= FourDL_canvas.create_text(240,20,text="")
    FourDaysLaterTemp =FourDL_canvas.create_text(240,40,text="")
    FourDaysLaterFeelsLike =FourDL_canvas.create_text(400,30,text="")

    FiveDL_canvas = tk.Canvas(root,width=500,height=60, bg="lightblue",highlightthickness=1,highlightbackground="black")
    FiveDL_canvas.grid(row=9,column=0,columnspan=5,pady=5)
    FiveDaysLaterDate = FiveDL_canvas.create_text(80, 20, text="", anchor="w")
    FiveDaysLaterDescription = FiveDL_canvas.create_text(80, 40, text=" ", anchor="w")
    FiveDaysLaterHumidity= FiveDL_canvas.create_text(240,20,text="")
    FiveDaysLaterTemp =FiveDL_canvas.create_text(240,40,text="")
    FiveDaysLaterFeelsLike =FiveDL_canvas.create_text(400,30,text="")

    root.mainloop()



if __name__ =="__main__":
    main()