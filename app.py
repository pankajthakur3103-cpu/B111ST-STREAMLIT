import streamlit as st 
import pandas as pd
import numpy as np

st.title ('Hello Everyone This is our First Application') 
st.write('Our Application is written in Python')

data=pd.DataFrame({'Name':['Mrityunjay Sharma','Rohit','Virat','Rahul','Yuvi'],'Marks':[90,89,88,85,95]})

st.write('Below are the details of Participants')
st.write(data)  
chart_data=pd.DataFrame(np.random.randn(20,3),columns=['A','B','C'])
st.bar_chart(chart_data)
st.scatter_chart(chart_data)