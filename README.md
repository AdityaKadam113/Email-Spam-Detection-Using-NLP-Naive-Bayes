# 📧 Email Spam Detection Using NLP and Naive Bayes

## 📌 Project Overview

Email Spam Detection is a Machine Learning project that classifies email messages into two categories:

- **Spam (1):** Unwanted, promotional, fraudulent, or suspicious emails.
- **Not Spam (0):** Legitimate email messages.

This project uses Natural Language Processing (NLP), TF-IDF Vectorization, and the Multinomial Naive Bayes algorithm to identify spam emails based on their textual content.

The application also includes an interactive Streamlit interface where users can enter an email message and check its classification.

---

## 🎯 Problem Statement

Email spam is a common problem that affects individuals and organizations. Spam emails may contain unwanted advertisements, misleading offers, fraudulent messages, and suspicious links.

Manually identifying spam emails is time-consuming.

The objective of this project is to develop an NLP-based Machine Learning model that automatically analyzes email content and classifies messages as spam or legitimate.

---

## 🎯 Project Objectives

- Build an automated email spam classification system.
- Apply NLP techniques for text preprocessing.
- Convert textual data into numerical features using TF-IDF.
- Train a Multinomial Naive Bayes classifier.
- Evaluate the model using classification metrics.
- Develop an interactive Streamlit application.

---

## 📂 Dataset Information

**Dataset Name:** `Email_Spam_Detection_Dataset.csv`

The dataset contains email messages and their corresponding spam labels.

### Dataset Columns

| Column | Description |
|---|---|
| message_content | Contains the email text |
| is_spam | Target variable |

### Target Variable

| Value | Meaning |
|---|---|
| 0 | Not Spam |
| 1 | Spam |

---

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Natural Language Processing (NLP)
- NLTK
- Scikit-learn
- TF-IDF Vectorization
- Multinomial Naive Bayes
- Matplotlib
- Seaborn
- Joblib
- Streamlit

---

## 🔄 Project Workflow

1. Dataset Collection
2. Data Loading
3. Data Cleaning
4. Duplicate and Missing Value Handling
5. Text Preprocessing
6. Lowercase Conversion
7. Special Character Removal
8. Stopword Removal
9. Train-Test Split
10. TF-IDF Vectorization
11. Multinomial Naive Bayes Model Training
12. Model Evaluation
13. Model Saving
14. Streamlit Deployment

---

## 🧠 NLP Techniques

### 1. Text Cleaning
- Convert text into lowercase.
- Remove punctuation and special characters.
- Remove unnecessary spaces.

### 2. Stopword Removal

Remove common English words that may not contribute much to classification, such as:
- the
- is
- are
- a
- an
- and

### 3. TF-IDF Vectorization

Term Frequency-Inverse Document Frequency converts email text into numerical feature vectors.

It gives importance to words based on their frequency in a document and across the dataset.

### 4. Multinomial Naive Bayes

Multinomial Naive Bayes is a probabilistic classification algorithm commonly used for text classification.

It learns patterns from the training emails and predicts whether a new email is spam or legitimate.

---

## 🤖 Machine Learning Model

**Algorithm:** Multinomial Naive Bayes

**Feature Extraction:** TF-IDF Vectorizer

**Classification Type:** Binary Classification

**Classes:**
- Spam
- Not Spam

---

## 📊 Model Evaluation

The model is evaluated using the following metrics:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

### Evaluation Metrics

| Metric | Description |
|---|---|
| Accuracy | Overall correct predictions |
| Precision | Correct spam predictions among all predicted spam |
| Recall | Actual spam emails correctly detected |
| F1-Score | Balance between precision and recall |
| Confusion Matrix | Displays correct and incorrect predictions |

*Add your actual model evaluation results after running the notebook. No performance values are assumed in this README.*

---

## 🖥️ Streamlit Application

The project includes an interactive web application.

### Features

- Enter custom email messages.
- Automatically preprocess email text.
- Detect spam and legitimate emails.
- Display spam probability.
- Display legitimate probability.
- Simple and user-friendly interface.

---

## 📁 Project Structure

```text
Email_Spam_Detection/
│
├── app.py
├── Spam_Detection.ipynb
├── Email_Spam_Detection_Dataset.csv
├── spam_detection_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
└── README.md
```

---



## 💾 Saved Model Files

The project saves two important files:

| File | Purpose |
|---|---|
| spam_detection_model.pkl | Trained Naive Bayes model |
| tfidf_vectorizer.pkl | Fitted TF-IDF vectorizer |

These files are loaded by the Streamlit application to make predictions without retraining the model.

---

## 🚀 Future Enhancements

- Improve model performance using larger datasets.
- Compare Multinomial Naive Bayes with Logistic Regression and SVM.
- Experiment with CountVectorizer and Word2Vec.
- Add email attachment analysis.
- Detect phishing emails and suspicious URLs.
- Deploy the application online.
- Explore advanced NLP models such as BERT.

---

## ⚠️ Limitations

- Model performance depends on dataset quality and size.
- Unseen words and new spam patterns may affect predictions.
- Spam probability is a model estimate, not a guarantee.
- The current model analyzes email text only.

---

## 👨‍💻 Author

**Aditya Kadam**

Computer Engineering Student | AI & Machine Learning Enthusiast

---

## ⭐ Conclusion

This project demonstrates how Natural Language Processing and Machine Learning can be combined to build an automated Email Spam Detection System.

By using TF-IDF Vectorization and Multinomial Naive Bayes, the system learns patterns from email text and classifies messages into spam and legitimate categories.


## 📊 Model Evaluation

The Multinomial Naive Bayes model was evaluated using test data.

### Accuracy Results

| Metric | Score |

| Accuracy | 1.00 |
| Accuracy Percentage | 100% |

### Evaluation Metrics

- **Accuracy:** 100% — all test samples were classified correctly.
- **Precision:** To be updated from classification report.
- **Recall:** To be updated from classification report.
- **F1-Score:** To be updated from classification report.

### Important Note

The model achieved 100% accuracy on the current test dataset. However, this result does not guarantee perfect performance on unseen real-world emails.

Further testing with a larger, diverse dataset is recommended to check generalization and avoid potential data leakage or overfitting.