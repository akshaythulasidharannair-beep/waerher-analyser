import streamlit as st
from weatherapi import get_weather
from recommender import recommend_activity

st.title("🌦️ UAE Weather Activity Recommender")

city = st.text_input("Enter UAE City", "Dubai")

if st.button("Get Recommendation"):

    weather = get_weather(city)

    if weather:

        st.subheader(f"Weather in {weather['city']}")

        st.write(f"Temperature: {weather['temperature']} °C")
        st.write(f"Condition: {weather['condition']}")

        activities = recommend_activity(
            weather["temperature"],
            weather["condition"]
        )

        st.subheader("Recommended Activities")

        for activity in activities:
            st.write("✅", activity)

    else:
        st.error("Could not fetch weather data")