import streamlit as st
from streamlit_folium import st_folium
import folium
from geopy.geocoders import Nominatim
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- LOGIN / LOGOUT SYSTEM ----------------
# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login():
    st.session_state.logged_in = True

def logout():
    st.session_state.logged_in = False

# Show login/logout buttons
if not st.session_state.logged_in:
    st.sidebar.subheader("Login")
    username = st.sidebar.text_input("Username","admin")
    password = st.sidebar.text_input("Password" ,"1234", type="password")
    if st.sidebar.button("Login"):
        # Simple check (replace with real auth logic)
        if username == "admin" and password == "1234":
            login()
            st.sidebar.success("Logged in successfully!")
        else:
            st.sidebar.error("Invalid credentials")
else:
    st.sidebar.success("You are logged in")
    if st.sidebar.button("Logout"):
        logout()

# ---------------- MAIN APP ----------------
if st.session_state.logged_in:
    st.title("MY PROJECT INDIA MAP")
    st.text("Enter state name and click the map pointer for some cool information")

    location = [20.5937, 78.9629]
    city_name = st.text_input("Enter the state name", placeholder='e.g. TamilNadu, Haryana, Uttar Pradesh')

    # Default India coordinates
    location = [20.5937, 78.9629]
    zoom = 10

    if city_name:
        geolocator = Nominatim(user_agent="streamlit_map_app")
        loc = geolocator.geocode(city_name)

        if loc:
            location = [loc.latitude, loc.longitude]
            zoom = 6
            st.success(f"Found: {loc.address}")
        else:
            st.error("Wrong entry")

    m = folium.Map(location=location, zoom_start=zoom)
    folium.Marker(location,
                  popup=f"Hello from {city_name or 'INDIA'}",
                  tooltip="click me",
                  icon=folium.Icon(color="red", icon='heart', prefix='fa')
    ).add_to(m)

    map_data = st_folium(m, width=800, height=800)

    if map_data and map_data.get("last_object_clicked"):
        st.sidebar.header(f"Details for {city_name or 'INDIA'}")

        # Example datasets for different states
        state_data = {
            "TamilNadu": {
                "it_companies": {"Infosys": 25, "TCS": 40, "Wipro": 20, "Others": 15},
                "languages": {"Tamil": 80, "English": 15, "Others": 5}
            },
            "Haryana": {
                "it_companies": {"Infosys": 20, "TCS": 30, "Wipro": 25, "Others": 25},
                "languages": {"Hindi": 70, "English": 20, "Punjabi": 10}
            },
            "Default": {
                "it_companies": {"Infosys": 4, "TCS": 3, "Wipro": 5, "Others": 6},
                "languages": {"Hindi": 50, "English": 30, "Regional": 20}
            }
        }

        # Pick dataset based on city_name
        data = state_data.get(city_name, state_data["Default"])

        # IT companies pie chart
        fig1, ax1 = plt.subplots()
        ax1.pie(data["it_companies"].values(), labels=data["it_companies"].keys(), autopct='%1.1f%%')
        ax1.set_title(f"IT Companies Distribution in {city_name or 'INDIA'}")
        st.sidebar.pyplot(fig1)

        # Languages pie chart
        fig2, ax2 = plt.subplots()
        ax2.pie(data["languages"].values(), labels=data["languages"].keys(), autopct='%1.1f%%')
        ax2.set_title(f"Languages Spoken in {city_name or 'INDIA'}")
        st.sidebar.pyplot(fig2)
else:
    st.warning("Please log in to access the map and chart.")