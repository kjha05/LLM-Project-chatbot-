import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Step 1: Load Data
st.title("Simple Linear Regression - Salary Prediction")
st.header("Step 1: Load and Display Data")
uploaded_file = st.file_uploader("Upload CSV file", type="csv")

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.dataframe(data)

    # Step 2: Visualize the data
    st.header("Step 2: Visualize Salary vs Experience")
    fig, ax = plt.subplots()
    ax.scatter(data["YearsExperience"], data["Salary"], color='blue')
    ax.set_xlabel("Years of Experience")
    ax.set_ylabel("Salary")
    ax.set_title("Scatter Plot")
    st.pyplot(fig)

    # Step 3: Train Model
    st.header("Step 3: Train Linear Regression Model")
    X = data[["YearsExperience"]]
    y = data["Salary"]

    # Step 4: Splitting the data into training and test set
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Step 5: Train the model
    regressor = LinearRegression()
    regressor.fit(X_train, y_train)
    st.success("Model Trained Successfully!")

    # Step 6: Visualize the Regression line
    st.header("Step 4: Visualize Regression Line")
    fig2, ax2 = plt.subplots()
    ax2.scatter(X, y, color='blue', label='Actual data')
    ax2.plot(X, regressor.predict(X), color='red', label='Regression Line')
    ax2.set_xlabel("Years of Experience")
    ax2.set_ylabel("Salary")
    ax2.legend()
    st.pyplot(fig2)

    # Step 7: Make predictions
    st.header("Step 5: Predict Salary")
    experience = st.number_input(
        "Enter years of experience:", min_value=0.0, step=0.1
    )

    if st.button("Predict Salary"):
        prediction = regressor.predict(pd.DataFrame({
            "YearsExperience": [experience]
        }))
        st.success(f"Predicted Salary: {prediction[0]:,.2f}")