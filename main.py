import streamlit as st
import geopandas as gpd
import folium
from streamlit_folium import folium_static

st.set_page_config(page_title="Agri-GeoAnalytics", layout="wide")
st.title("🌾 Agri-GeoAnalytics Dashboard")
st.markdown("Explore agricultural data and geospatial insights.")

# Add placeholder for future maps/analysis
st.info("NDVI, Crop Health, and Satellite Imagery Tools will be added here soon!")

# Example map placeholder
m = folium.Map(location=[20.5937, 78.9629], zoom_start=5)
folium_static(m)
