Movie Review Sentiment Analysis

A machine learning project that analyzes movie reviews and predicts whether a review expresses Positive or Negative sentiment.


Dataset: [Add your dataset source/link here]

Problem

People share their opinions about movies through online reviews. Manually analyzing thousands of reviews takes time.

This project uses Machine Learning and Natural Language Processing (NLP) to automatically classify movie reviews as positive or negative.

Data

- Dataset: Movie reviews dataset
- Input: Movie review text
- Output: Positive or Negative sentiment
- Data preprocessing: Removed unnecessary characters, punctuation and unwanted text.
- Converted text data into numerical features using TF-IDF.

What I did

1. Explored the dataset and analyzed positive and negative reviews.
2. Cleaned the text by removing unnecessary characters, punctuation and stopwords.
3. Converted text into numerical features using TF-IDF Vectorization.
4. Trained and tested machine learning models for sentiment classification.
5. Evaluated model performance using accuracy and other evaluation metrics.
6. Saved the trained model and TF-IDF vectorizer using Pickle.
7. Built a Streamlit application to predict the sentiment of movie reviews.

Charts

"Sentiment Distribution" (images/sentiment_distribution.png)

"Model Comparison" (images/model_comparison.png)

"Confusion Matrix" (images/confusion_matrix.png)

Results

Model| Accuracy| F1 Score
Logistic Regression| 0.893| 0.894| 0.893
Linear SVM| 0.885| 0.885| 0.885
Naive Bayes| 0.859| 0.860| 0.859

Best Model: Logistic Regression was the best performing model among the three models 

My Findings

- Movie reviews contain useful words and phrases that help identify sentiment.
- Text preprocessing improves the quality of the input data.
- TF-IDF converts text reviews into numerical features for machine learning.
- The trained model can predict whether a new movie review is positive or negative.
- The Streamlit application makes the prediction process simple and interactive.

App

The Streamlit application allows users to:

- Enter a movie review.
- Submit the review for analysis.
- Get a Positive or Negative sentiment prediction.
- View the prediction through a simple user interface.

"App Screenshot" (images/app_screenshot.png)

How to Run

Install the required libraries:

pip install -r requirements.txt

Run the Streamlit application:

python -m streamlit run app.py

Files

- "movie_review_sentiment_analysis.ipynb" – Complete project code, data preprocessing, training and evaluation.
- "app.py" – Streamlit application.
- "model.pkl" – Saved machine learning model.
- "tfidf.pkl" – Saved TF-IDF vectorizer.
- "requirements.txt" – Required Python libraries.
- "data/" – Dataset files.
- "images/" – Charts, confusion matrix and application screenshots.

Tools and Technologies

Python, Pandas, NumPy, Scikit-learn, NLTK, Matplotlib, Seaborn, TF-IDF, Streamlit, Pickle, GitHub.

---

Developed by: [Your Name]
Course: BCA
Project: Movie Review Sentiment Analysis
Programme: AI/ML Project Training
College: [Your College Name]
