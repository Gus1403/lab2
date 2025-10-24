import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
)

st.title("Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")

st.divider()
st.header("Load Data")

csv_data = None
json_data = None

if os.path.exists('data.csv'):
    csv_data = pd.read_csv('data.csv')

if os.path.exists('data.json'):
    with open('data.json') as f:
        json_data = json.load(f)

st.divider()
st.header("Graphs")

st.subheader("Video Game Hours Per Day")
st.write("This shows how many hours I play video games each day.")
if json_data:
    labels = [item['label'] for item in json_data['data_points']]
    values = [item['value'] for item in json_data['data_points']]
    df = pd.DataFrame({'Day': labels, 'Hours': values})
    df = df.set_index('Day')
    st.bar_chart(df)

st.divider()

st.subheader("Survey Data Filter")
st.write("Use the slider to filter the data by value.")

if csv_data is not None and len(csv_data) > 0:
    max_val = int(csv_data['Value'].max()) if csv_data['Value'].dtype in ['int64', 'float64'] else 100
    min_val = int(csv_data['Value'].min()) if csv_data['Value'].dtype in ['int64', 'float64'] else 0
    
    if 'slider_val' not in st.session_state:
        st.session_state.slider_val = max_val
    
    slider = st.slider("Filter by maximum value", min_val, max_val, st.session_state.slider_val)
    
    if slider != st.session_state.slider_val:
        st.session_state.slider_val = slider
    
    csv_data['Value'] = pd.to_numeric(csv_data['Value'], errors='coerce')
    filtered = csv_data[csv_data['Value'] <= st.session_state.slider_val]
    
    if len(filtered) > 0:
        chart_df = filtered.set_index('Category')
        st.line_chart(chart_df)
    else:
        st.write("No data to display")
else:
    st.write("No CSV data available")

st.divider()

st.subheader("Select Days to Display")
st.write("Choose which days to show on the chart.")

if json_data:
    labels = [item['label'] for item in json_data['data_points']]
    
    if 'selected_days' not in st.session_state:
        st.session_state.selected_days = labels
    
    selected = st.multiselect("Select days:", labels, default=st.session_state.selected_days)
    
    if selected != st.session_state.selected_days:
        st.session_state.selected_days = selected
    
    if len(st.session_state.selected_days) > 0:
        filtered_data = [item for item in json_data['data_points'] if item['label'] in st.session_state.selected_days]
        chart_labels = [item['label'] for item in filtered_data]
        chart_values = [item['value'] for item in filtered_data]
        df2 = pd.DataFrame({'Day': chart_labels, 'Hours': chart_values})
        df2 = df2.set_index('Day')
        st.area_chart(df2)
    else:
        st.write("Select at least one day")
