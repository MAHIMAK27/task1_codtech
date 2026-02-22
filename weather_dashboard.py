import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

API_KEY = "4064e48d1085a0ba71c5b09d4ea4353d"

st.title("🌦 Weather Dashboard")

city = st.text_input("Enter City", "London")

if st.button("Get Weather"):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        st.error(data)
    else:
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]

        st.success("Data Loaded!")

        st.metric("Temperature (°C)", temp)
        st.metric("Humidity (%)", humidity)

        df = pd.DataFrame({
            "Metric": ["Temperature", "Humidity"],
            "Value": [temp, humidity]
        })

        fig, ax = plt.subplots()
        ax.bar(df["Metric"], df["Value"])
        st.pyplot(fig)