import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
data = pd.read_csv('Summer_olympic_Medals.csv')

st.set_page_config(page_title="Olympic Athletes Dashboard", layout="wide")
st.title("Olympic Athletes Data Visualization")

# Sidebar - Filter options
st.sidebar.header("Filter Athletes")
countries = data['Country_Name'].unique().tolist()
years = sorted(data['Year'].unique())

selected_countries = st.sidebar.multiselect("Select Country(s)", countries, default=countries[:5])
selected_years = st.sidebar.slider("Select Year Range", min_value=min(years), max_value=max(years), value=(min(years), max(years)))

filtered_data = data[
    (data['Country_Name'].isin(selected_countries)) &
    (data['Year'] >= selected_years[0]) &
    (data['Year'] <= selected_years[1])
]

# Key Metrics
st.subheader("Key Metrics")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Entries", len(filtered_data))
col2.metric("Total Gold", filtered_data['Gold'].sum())
col3.metric("Total Silver", filtered_data['Silver'].sum())
col4.metric("Total Bronze", filtered_data['Bronze'].sum())

# Medals by Country
st.subheader("Medals by Country")
medals_country = filtered_data.groupby('Country_Name')[['Gold', 'Silver', 'Bronze']].sum().reset_index()
medals_country['Total'] = medals_country[['Gold', 'Silver', 'Bronze']].sum(axis=1)
medals_country = medals_country.sort_values(by='Total', ascending=False)
fig1 = px.bar(medals_country, x='Country_Name', y=['Gold', 'Silver', 'Bronze'],
              title='Medals by Country',
              labels={'value':'Medals', 'Country_Name':'Country'},
              barmode='stack')
st.plotly_chart(fig1, use_container_width=True)

# Medals Over Time
st.subheader("Medals Over Time")
medals_year = filtered_data.groupby('Year')[['Gold', 'Silver', 'Bronze']].sum().reset_index()
medals_year['Total'] = medals_year[['Gold', 'Silver', 'Bronze']].sum(axis=1)
fig2 = px.line(medals_year, x='Year', y=['Gold', 'Silver', 'Bronze', 'Total'], markers=True, title='Medals Over Time')
st.plotly_chart(fig2, use_container_width=True)

# Athlete Table
st.subheader("Medals Table")
st.dataframe(filtered_data[['Year', 'Host_country', 'Host_city', 'Country_Name', 'Country_Code', 'Gold', 'Silver', 'Bronze']].sort_values(by=['Year', 'Country_Name']))

# Map Visualization (if location available)
if 'City' in data.columns:
    st.subheader("Host Cities Map")
    city_counts = data.groupby(['City', 'Country']).size().reset_index(name='Count')
    if 'Latitude' in data.columns and 'Longitude' in data.columns:
        fig_map = px.scatter_mapbox(city_counts, lat='Latitude', lon='Longitude', size='Count', color='Country',
                                    hover_name='City', zoom=1, mapbox_style='open-street-map',
                                    title='Host Cities by Number of Events')
        st.plotly_chart(fig_map, use_container_width=True)
    else:
        st.info("Latitude/Longitude columns not found for map visualization.")
