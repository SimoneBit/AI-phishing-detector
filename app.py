import streamlit as st
import pickle
import numpy as np

# Load the model and TF-IDF vectorizer
@st.cache_resource
def load_models():
    with open('models//email_classifierColab.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('models//tfidf_vectorizerColab.pkl', 'rb') as f:
        tfidf = pickle.load(f)
    return model, tfidf

model, tfidf = load_models()

# Prediction function
def predict_email(subject, body):
    # Transform the text with the vectorizer
    subject_features = tfidf.transform([subject]).toarray()
    body_features = tfidf.transform([body]).toarray()
    # Prediction
    email_features = np.concatenate([subject_features, body_features], axis=1)
    prediction = model.predict(email_features)
    return "Phishing" if prediction[0] == 0 else "Legitimate"

# Web App UI
st.title("Email Phishing Detector")
st.subheader("Check if an email is phishing or legitimate")

# Input for email subject and body
subject = st.text_input("Email Subject", placeholder="Enter the email subject here...")
body = st.text_area("Email Body", placeholder="Enter the email body here...")

# Button to make the prediction
if st.button("Check Email"):
    if subject.strip() == "" and body.strip() == "":
        st.warning("Please enter the email subject or body.")
    else:
        # Prediction
        result = predict_email(subject, body)
        if result == "Phishing":
            st.error("⚠️ The email is classified as *Phishing*!")
        else:
            st.success("✅ The email is classified as *Legitimate*!")

# Footer
st.markdown("---")
