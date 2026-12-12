# penguin_app.py
# Penguin Species Prediction App (Deployment Ready)

import numpy as np
import pandas as pd
import streamlit as st

from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Penguin Species Prediction",
    page_icon="🐧",
    layout="centered"
)

# --------------------------------------------------
# Load and Prepare Data
# --------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("penguin-species.csv")
    df.dropna(inplace=True)

    # Encode categorical columns
    df["label"] = df["species"].map({
        "Adelie": 0,
        "Chinstrap": 1,
        "Gentoo": 2
    })

    df["sex"] = df["sex"].map({
        "Male": 0,
        "Female": 1
    })

    df["island"] = df["island"].map({
        "Biscoe": 0,
        "Dream": 1,
        "Torgersen": 2
    })

    return df


df = load_data()

# --------------------------------------------------
# Feature & Target
# --------------------------------------------------
X = df[
    [
        "island",
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g",
        "sex",
    ]
]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.33, random_state=42
)

# --------------------------------------------------
# Train Models (Cached)
# --------------------------------------------------
@st.cache_resource
def train_models():
    svc = SVC(kernel="linear")
    svc.fit(X_train, y_train)

    log_reg = LogisticRegression(max_iter=200)
    log_reg.fit(X_train, y_train)

    rf = RandomForestClassifier(
        n_estimators=100, random_state=42
    )
    rf.fit(X_train, y_train)

    return svc, log_reg, rf


svc_model, log_reg_model, rf_model = train_models()

# --------------------------------------------------
# Prediction Function
# --------------------------------------------------
def predict_species(
    model,
    island,
    bill_length_mm,
    bill_depth_mm,
    flipper_length_mm,
    body_mass_g,
    sex,
):
    label = model.predict(
        np.array(
            [
                [
                    island,
                    bill_length_mm,
                    bill_depth_mm,
                    flipper_length_mm,
                    body_mass_g,
                    sex,
                ]
            ]
        )
    )[0]

    species_map = {
        0: "Adelie",
        1: "Chinstrap",
        2: "Gentoo",
    }

    return species_map[label]

# --------------------------------------------------
# App UI
# --------------------------------------------------
st.title("🐧 Penguin Species Prediction App")

st.sidebar.title("Model Inputs")

# Sidebar Inputs
bill_length_mm = st.sidebar.slider(
    "Bill Length (mm)",
    float(df["bill_length_mm"].min()),
    float(df["bill_length_mm"].max()),
)

bill_depth_mm = st.sidebar.slider(
    "Bill Depth (mm)",
    float(df["bill_depth_mm"].min()),
    float(df["bill_depth_mm"].max()),
)

flipper_length_mm = st.sidebar.slider(
    "Flipper Length (mm)",
    float(df["flipper_length_mm"].min()),
    float(df["flipper_length_mm"].max()),
)

body_mass_g = st.sidebar.slider(
    "Body Mass (g)",
    float(df["body_mass_g"].min()),
    float(df["body_mass_g"].max()),
)

sex_text = st.sidebar.selectbox("Sex", ("Male", "Female"))
sex = 0 if sex_text == "Male" else 1

island_text = st.sidebar.selectbox(
    "Island", ("Biscoe", "Dream", "Torgersen")
)

island_map = {
    "Biscoe": 0,
    "Dream": 1,
    "Torgersen": 2,
}
island = island_map[island_text]

classifier = st.sidebar.selectbox(
    "Classifier",
    (
        "Random Forest Classifier",
        "Logistic Regression",
        "Support Vector Machine",
    ),
)

# --------------------------------------------------
# Prediction Button
# --------------------------------------------------
if st.sidebar.button("Predict"):
    if classifier == "Random Forest Classifier":
        model = rf_model
    elif classifier == "Logistic Regression":
        model = log_reg_model
    else:
        model = svc_model

    species = predict_species(
        model,
        island,
        bill_length_mm,
        bill_depth_mm,
        flipper_length_mm,
        body_mass_g,
        sex,
    )

    accuracy = model.score(X_test, y_test)

    st.success(f"🐧 Predicted Species: **{species}**")
    st.info(f"📊 Model Accuracy: **{accuracy:.2f}**")

# --------------------------------------------------
# Sidebar Footer (WhiteHat Jr Credit)
# --------------------------------------------------
st.sidebar.markdown("---")
st.sidebar.markdown(
    "**📘 Note: " 
    "These projects were created during my learning journey at **WhiteHat Jr**. "
)

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit & Scikit-Learn")
