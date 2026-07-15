import streamlit as st
import joblib
import pandas as pd

model = joblib.load("kmeans_happiness_model.pkl")

st.title("Country Happiness Cluster Predictor")
st.write("Group countries based on happiness using the K-Means algorithm.")

st.header("Enter the country features:")

overall_rank = st.number_input("Overall Rank", min_value=1, value=2)
gdp = st.number_input("GDP per Capita", min_value=0.0, max_value=2.0, value=1.38)
social_support = st.number_input("Social Support", min_value=0.0, max_value=2.0, value=1.57)
life_expectancy = st.number_input("Healthy Life Expectancy", min_value=0.0, max_value=1.5, value=1.00)
freedom = st.number_input("Freedom to Make Life Choices", min_value=0.0, max_value=1.0, value=0.59)
generosity = st.number_input("Generosity", min_value=0.0, max_value=1.0, value=0.25)
corruption = st.number_input("Perceptions of Corruption", min_value=0.0, max_value=1.0, value=0.41)

if st.button("Start Prediction"):
    input_data = pd.DataFrame([[overall_rank, gdp, social_support, life_expectancy, 
                                  freedom, generosity, corruption]],
                                columns=['Overall rank', 'GDP per capita', 'Social support', 
                                         'Healthy life expectancy', 'Freedom to make life choices',
                                         'Generosity', 'Perceptions of corruption'])
    
    cluster = model.predict(input_data)
    
    st.success(f"This country belongs to Cluster {cluster[0]}")
    
    if cluster[0] == 0:
        st.info("This group typically represents higher-happiness countries")
    else:
        st.info("This group typically represents lower-happiness countries")