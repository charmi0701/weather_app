import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()
st.set_page_config(page_title='weather app', page_icon='🌤️')

st.title('weather app 🌤️')

st.write('enter the city name and press the button and you get weather data')

city = st.text_input('enter the city name:'.strip())
API_KEY = os.getenv('WEATHER_API_KEY')
API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"


if(st.button('fetch weather data')):
   response = requests.get(API_URL)

   if(response.status_code == 200):
      data = response.json()

      st.success('weather data fetched succesful')
      
       #fetch the weather details in variable
      temperature = data['main']['temp'] #nested dictionary
      humidity = data['main']['humidity']
      wind_speed = data['wind']['speed']
      weather = data['weather'][0]['main']# inside list at 0 index and first dicctinary elementt and checck main daata is haze
      name = data['name']
      country = data['sys']['country']

      st.subheader(f'weather for {name},{country}')

      col1,col2 = st.columns(2)
      col3,col4 = st.columns(2)
      col1.metric('Temperature',f'{temperature}℃')
      col2.metric('Humidity',f'{humidity}%')
      col3.metric('Wind Speed',f'{wind_speed}m/s')
      col4.metric('Weather',f'{weather}')# here we add emojis also

   else:
      st.error('invalid city name')

 
#print(type(data))
#strip: extra space are remove and also trinming use
