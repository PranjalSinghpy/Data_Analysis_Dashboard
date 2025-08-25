import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------
# Sidebar: Upload CSV
# ------------------------------
st.sidebar.header("Upload Your Dataset")
uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # Load data
    df = pd.read_csv(uploaded_file)

    # ------------------------------
    # Main Title
    # ------------------------------
    st.title("📊 Data Analysis Dashboard")
    st.write("Interactive dashboard using **Streamlit, Pandas, Matplotlib**")

    # ------------------------------
    # Show Dataset
    # ------------------------------
    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    # ------------------------------
    # Basic Stats
    # ------------------------------
    st.subheader("📈 Dataset Summary")
    st.write(df.describe())

    # ------------------------------
    # Column Selector
    # ------------------------------
    numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns

    st.sidebar.subheader("Choose Columns to Visualize")
    x_axis = st.sidebar.selectbox("X-Axis", numeric_columns)
    y_axis = st.sidebar.selectbox("Y-Axis", numeric_columns)

    # ------------------------------
    # Plot
    # ------------------------------
    st.subheader("📉 Scatter Plot")
    fig, ax = plt.subplots()
    ax.scatter(df[x_axis], df[y_axis], alpha=0.7)
    ax.set_xlabel(x_axis)
    ax.set_ylabel(y_axis)
    st.pyplot(fig)

    # ------------------------------
    # Histogram
    # ------------------------------
    st.subheader("📊 Histogram")
    selected_col = st.sidebar.selectbox("Column for Histogram", numeric_columns)
    fig2, ax2 = plt.subplots()
    ax2.hist(df[selected_col], bins=20, color='skyblue', edgecolor='black')
    ax2.set_xlabel(selected_col)
    ax2.set_ylabel("Frequency")
    st.pyplot(fig2)

else:
    st.write("👆 Upload a CSV file to start analyzing.")
