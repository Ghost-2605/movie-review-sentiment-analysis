# Movie Review Sentiment Analysis

A machine learning project that analyzes movie reviews and predicts
whether a review expresses **Positive** or **Negative** sentiment.


**Dataset:https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews

## Problem

People share their opinions about movies through online reviews.
Manually analyzing thousands of reviews takes time.

This project uses Machine Learning and Natural Language Processing (NLP)
to automatically classify movie reviews as positive or negative.

## Data

-   **Dataset:** Movie reviews dataset
-   **Input:** Movie review text
-   **Output:** Positive or Negative sentiment
-   **Data preprocessing:** Removed unnecessary characters, punctuation
    and unwanted text.
-   Converted text data into numerical features using TF-IDF.

## What I Did

1.  Explored the dataset and analyzed positive and negative reviews.
2.  Cleaned the text by removing unnecessary characters, punctuation and
    stopwords.
3.  Converted text into numerical features using TF-IDF Vectorization.
4.  Trained three machine learning models: Logistic Regression, Linear
    SVM and Naive Bayes.
5.  Evaluated model performance using classification metrics.
6.  Saved the trained model and TF-IDF vectorizer using Pickle.
7.  Built a Streamlit application to predict the sentiment of movie
    reviews.

## Charts

### 1. Review Length Distribution

![Review Length Distribution](images/01_review_length.png)

The histogram shows that most movie reviews have a length between 500
and 1,500 characters. The frequency decreases as review length
increases, indicating that shorter reviews are more common than longer
reviews.

### 2. Review Length by Sentiment

![Review Length by Sentiment](images/01_review_sentiment.png)

The boxplot shows that negative reviews have a slightly higher median
review length than positive reviews. Both sentiment groups contain
several outliers, indicating that some reviews are much longer than
others.


  Model                   Score 1   Score 2   Score 3
  --------------------- --------- --------- ---------
  Logistic Regression       0.893     0.894     0.893
  Linear SVM                0.885     0.885     0.885
  Naive Bayes               0.859     0.860     0.859

**Best Model: Logistic Regression**

Logistic Regression achieved the highest reported scores among the three
models.

## My Findings

-   Most movie reviews have a length between 500 and 1,500 characters.
-   Shorter reviews are more common than longer reviews.
-   Negative reviews have a slightly higher median review length than
    positive reviews.
-   Both positive and negative reviews contain several unusually long
    reviews.
-   Text preprocessing helps prepare the reviews for machine learning.
-   TF-IDF converts text reviews into numerical features.
-   Logistic Regression performed better than Linear SVM and Naive Bayes
    in the reported model scores.
-   The trained model can predict whether a new movie review is positive
    or negative.

## App

The Streamlit application allows users to:

-   Enter a movie review.
-   Submit the review for analysis.
-   Get a Positive or Negative sentiment prediction.
-   View the prediction through a simple user interface.

![App Screenshot](app_screenshot.png)

## How to Run

**Step 1: Install the required libraries**

``` bash
pip install -r requirements.txt
```

**Step 2: Run the Streamlit application**

``` bash
python -m streamlit run app.py
```

## Files

-   `movie_review_sentiment_analysis.ipynb` -- Complete project code,
    data preprocessing, training and evaluation.
-   `app.py` -- Streamlit application.
-   `model.pkl` -- Saved machine learning model.
-   `tfidf.pkl` -- Saved TF-IDF vectorizer.
-   `requirements.txt` -- Required Python libraries.
-   `data/` -- Dataset files.
-   `images/` -- Charts, confusion matrix and application screenshots.

## Tools and Technologies

Python, Pandas, NumPy, Scikit-learn, NLTK, Matplotlib, Seaborn, TF-IDF,
Streamlit, Pickle and GitHub.

------------------------------------------------------------------------

**Developed by:** \[Joshua Jeetan Lobo\]

**Course:** BCA

**Project:** Movie Review Sentiment Analysis

**Programme:** AI/ML Project Training

**College:** \[Dr B.B Hegde First Grade College Kundapura\]
