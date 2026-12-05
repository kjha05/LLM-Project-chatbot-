import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures

# Step 1: Load Data
st.title("Polynomial Regression - Exam Score Prediction")
st.header("Step 1: Load and Display Data")

uploaded_file = st.file_uploader("Upload CSV file", type="csv")

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.dataframe(data)

    # Step 2: Visualization of Data
    st.header("Step 2: Visualize Study Hours vs Exam Score")

    fig, ax = plt.subplots()
    ax.scatter(data["Study_Hours"], data["Exam_Score"], color="blue")
    ax.set_xlabel("Study Hours")
    ax.set_ylabel("Exam Score")
    ax.set_title("Scatter Plot")
    st.pyplot(fig)

    # Step 3: Convert Data into Polynomial Features
    st.header("Step 3: Convert Data into Polynomial Features")

    x = data[["Study_Hours"]]
    y = data[["Exam_Score"]]

    poly = PolynomialFeatures(degree=2)
    x_poly = poly.fit_transform(x)

    st.success("Polynomial Features Created Successfully!")

    # Step 4: Split Data into Training and Testing Sets
    x_train, x_test, y_train, y_test = train_test_split(
        x_poly, y, test_size=0.2, random_state=42
    )

    # Step 5: Train the Polynomial Regression Model
    st.header("Step 4: Train Polynomial Regression Model")

    regressor = LinearRegression()
    regressor.fit(x_train, y_train)

    st.success("Model Trained Successfully!")

    # Step 6: Visualize Polynomial Regression Curve
    st.header("Step 5: Visualize Polynomial Regression Curve")

    x_range = pd.DataFrame({
        "Study_Hours": sorted(x["Study_Hours"])
    })

    x_range_poly = poly.transform(x_range)
    y_pred = regressor.predict(x_range_poly)

    fig2, ax2 = plt.subplots()
    ax2.scatter(x, y, color="blue", label="Actual Data")
    ax2.plot(
        x_range,
        y_pred,
        color="red",
        label="Polynomial Regression Curve"
    )

    ax2.set_xlabel("Study Hours")
    ax2.set_ylabel("Exam Score")
    ax2.legend()
    st.pyplot(fig2)

    # Step 7: Predict Exam Score
    st.header("Step 6: Predict Exam Score")

    hours = st.number_input(
        "Enter Study Hours:",
        min_value=0.0,
        max_value=20.0,
        step=0.1
    )

    if st.button("Predict Exam Score"):
        input_data = pd.DataFrame({"Study_Hours": [hours]})
        input_poly = poly.transform(input_data)

        prediction = regressor.predict(input_poly)

        st.success(f"Predicted Exam Score: {prediction[0][0]:.2f}")