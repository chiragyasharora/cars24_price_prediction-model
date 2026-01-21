import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

model = pd.read_pickle("car_pred")
print("Model loaded successfully.")

st.title("Car Price Prediction App")
df = pd.read_csv("cars24-car-price.csv")
st.dataframe(df.head())



st.barchart(data=df, x= "fueltype", y= "mileage")



