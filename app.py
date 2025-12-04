import streamlit as st

#---------------------------------------------
# Core Streamlit App Implementation
#---------------------------------------------

# App title and description
st.title("ChatterBox - Simple Streamlit App")
st.write("Welcome to your first Streamlit application!")

# Interactive elements
user_name = st.text_input("Enter your name:")
user_message = st.text_area("Enter your message:")

# Display results
if user_name:
    st.success(f"Hello, {user_name}!")

if user_message:
    st.info(f"Your message: {user_message}")

# Add a simple data visualization example
st.subheader("Sample Data Visualization")
import pandas as pd
import numpy as np

# Create sample data
data = pd.DataFrame({
    'x': range(10),
    'y': np.random.randn(10)
})

st.line_chart(data)

#---------------------------------------------
# Testing/Demo Section
#---------------------------------------------
if __name__ == "__main__":
    st.write("---")
    st.write("This is the main app file. Run with: streamlit run app.py")
