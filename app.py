import streamlit as st
import joblib
import re

# Page configuration
st.set_page_config(
    page_title="Movie Review Sentiment Analysis",
    page_icon="🎬",
    layout="centered"
)

# Title
st.title("🎬 Movie Review Sentiment Analysis")
st.write("Enter a movie review and I will tell you whether it is Positive or Negative.")

# Load model and vectorizer
@st.cache_resource
def load_files():
    model = joblib.load("sentiment_model.pkl")
    tfidf = joblib.load("tfidf.pkl")
    return model, tfidf

model, tfidf = load_files()

# Text cleaning function
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

# Input box
review = st.text_area(
    "Enter your movie review",
    placeholder="Example: This movie was amazing. The acting and story were excellent!"
)

# Predict sentiment
if st.button("Analyze Sentiment"):
    if review.strip() == "":
        st.warning("Please enter a movie review first.")

    else:
        vec = tfidf.transform([clean_text(review)])
        sentiment = str(model.predict(vec)[0])

        if sentiment.lower() == "positive":
            st.success("😊 Positive Review")

        elif sentiment.lower() == "negative":
            st.error("😞 Negative Review")

        else:
            st.info(f"Predicted Sentiment: {sentiment}")
