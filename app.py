import streamlit as st
import pandas as pd
import kagglehub
import matplotlib.pyplot as plt 
import plotly as px
import altair as alt
import os
import re

def load_data():
    #using pandas to lod the dataset
    df = pd.read_csv("incidents.csv")
    #add new columns
    incident_list = []
    location_list = []
    for value in df['Title'].astype(str):
        #list comprehension
        parts = [p.strip() for p in re.split(r'[,\,\-]\s*',value) if p.strip()]

        if len(parts) > 1:
            incident_list.append(parts[0])
            location_list.append(parts[-1])

        else:
            incident_list.append(parts[0])
            location_list.append(None)

    df["incident"] = incident_list
    df["location"] = location_list
    #more cleaning ops
    # conert dates
    df["year"] = df['End date'].str.split("-",n=1,expand=True)[0]

    return df 

def main():
    
    df = load_data()
    st.title("Nigeria Incidents App 2025")
    st.write(df.head(5))

    #filters
    #create filters
    filters={
        "incident":df["incident"].unique(),
        "location":df["location"].unique(),
        "year":df["year"].unique()
    }
    #user selection
    selected_filters={}

    #generate multi-select widgets dynamically
    for key, options in filters.items():
        selected_filters[key]=st.sidebar.multiselect(key,options)
    
    #parse the filtered content into the dataframe
    df = df.copy()

    #apply filtered selection to the data

    for key, selected_values in selected_filters.items():
        if selected_values:
            df = df[df[key].isin(selected_values)]

    #metrics

    st.subheader("Number of Incidents")
    #calculations
    no_of_incidents = df.shape[0]
    no_of_deaths = df["Number of deaths"].sum()

    #columns
    col1,col2 = st.columns(2)
    with col1:
        st.metric("no_of_incidents",no_of_incidents)
    
    with col2:
        st.metric("no of deaths",no_of_deaths)
    

    st.subheader("incidents value counts")
    temp1= df.incident.value_counts()
    st.write(temp1)

    st.subheader("incidents value counts")
    temp1 = df.incident.value_counts()
    st.dataframe(temp1)
    st.bar_chart

    # altair plotting library
    # bar chart
    chart1 = alt.Chart(temp1).mark_bar().encode(
        x=alt.X('count:Q', title="Incident count"),
        y=alt.Y('incident:N')
    ).properties(height=300)

    #display the chart
    st.altair_chart(chart1)


    




if __name__=="__main__":
    main()

