Human Infectious Disease Outbreak Prediction
This project is a simple machine learning web application that predicts the probability of a human infectious disease outbreak based on region, host genetic factors, and reported cases. It uses a lightweight Logistic Regression model for fast execution and a simplified dataset inspired by publicly available GISAID metadata.

Dataset
The dataset used here is a small, preprocessed CSV file containing:

Region (e.g., Asia, Europe, Africa)

Host genetic factor (GeneA, GeneB, GeneC)

Number of reported cases

Outbreak status (0 = no outbreak, 1 = outbreak)

This dataset is for demonstration purposes only and does not contain full real-world data.

Features
User selects region and genetic factor from dropdown menus

User enters the number of reported cases

Application predicts the outbreak probability in percentage

Lightweight model suitable for quick builds and deployment

Installation
Clone the repository or download the files.

Ensure Python is installed on your system.

Install dependencies:

nginx
Copy
Edit
pip install -r requirements.txt
Running Locally
arduino
Copy
Edit
streamlit run app.py
link to access deployed version; https://human-infectious-disease-outbreak-prediction-1.streamlit.app/
Deploying on Hugging Face Spaces
Push all files (app.py, requirements.txt, and dataset CSV) to a GitHub repository.

Create a new Space on Hugging Face.

Select Streamlit as the framework.

Connect the Space to your GitHub repository.

Wait for the build to complete. Your app will be live.

Usage
Select a region from the dropdown.

Select a genetic factor from the dropdown.

Enter the number of cases.


Click the Predict button to see the probability.
