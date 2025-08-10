import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
import streamlit as st

# Load dataset
data = pd.read_csv("human_infectious_outbreak_data.csv")

# Encode categorical variables
le_region = LabelEncoder()
le_gene = LabelEncoder()
data['region_enc'] = le_region.fit_transform(data['region'])
data['gene_enc'] = le_gene.fit_transform(data['genetic_factor'])

# Features & target
X = data[['region_enc', 'gene_enc', 'cases']]
y = data['outbreak']

# Train model (Logistic Regression for fast build)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LogisticRegression()
model.fit(X_train, y_train)

# Streamlit UI
st.title("Human Infectious Disease Outbreak Prediction with Host Genetic Factors")
st.write("Predict outbreak probability using region & host genetic factor.")

region_input = st.selectbox("Select Region:", le_region.classes_)
gene_input = st.selectbox("Select Genetic Factor:", le_gene.classes_)
cases_input = st.number_input("Enter Number of Cases:", min_value=0)

# Encode user input
region_code = le_region.transform([region_input])[0]
gene_code = le_gene.transform([gene_input])[0]

# Prediction
if st.button("Predict"):
    prob = model.predict_proba([[region_code, gene_code, cases_input]])[0][1]
    st.write(f"**Predicted Outbreak Probability:** {prob*100:.2f}%")
