import streamlit as st
import joblib
import re
import nltk
from nltk.corpus import stopwords

# Page Configuration
st.set_page_config(
    page_title="Email Spam Detection",
    page_icon="📧",
    layout="wide"
)

# Load Model and Vectorizer
@st.cache_resource
def load_model():
    model = joblib.load("spam_detection_model.pkl")
    tfidf = joblib.load("tfidf_vectorizer.pkl")
    return model, tfidf

model, tfidf = load_model()

# Download stopwords if required
try:
    stop_words = set(stopwords.words('english'))
except LookupError:
    nltk.download('stopwords')
    stop_words = set(stopwords.words('english'))

# Text Cleaning Function
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return ' '.join(words)


# Application UI
st.title("📧 Email Spam Detection System")

st.markdown("""
### NLP + TF-IDF + Multinomial Naive Bayes

Enter an email message below to check whether it is **Spam** or **Not Spam**.
""")

st.divider()

# Email Input
st.subheader("✉️ Enter Your Email")

email_text = st.text_area(
    "Email Message",
    placeholder="Enter your email content here...",
    height=200
)

# Prediction Button
if st.button("🔍 Detect Spam", use_container_width=True):

    if not email_text.strip():
        st.warning("Please enter an email message.")

    else:
        # Clean email
        cleaned_email = clean_text(email_text)

        # TF-IDF Transformation
        email_vector = tfidf.transform([cleaned_email])

        # Prediction
        prediction = model.predict(email_vector)

        probabilities = model.predict_proba(email_vector)

        spam_probability = probabilities[0][1] * 100
        legitimate_probability = probabilities[0][0] * 100

        st.divider()

        st.subheader("📊 Prediction Result")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Spam Probability",
                f"{spam_probability:.2f}%"
            )

        with col2:
            st.metric(
                "Legitimate Probability",
                f"{legitimate_probability:.2f}%"
            )

        if prediction[0] == 1:
            st.error("🚨 This email is classified as SPAM!")

        else:
            st.success("✅ This email is classified as NOT SPAM!")

        st.progress(float(spam_probability / 100))

        st.caption(
            "Prediction is based on the trained Naive Bayes model "
            "and should not be treated as a guaranteed spam determination."
        )

# Sidebar
st.sidebar.title("About Project")

st.sidebar.markdown("""
**Email Spam Detections**

Machine Learning Project

**Technologies:**
- Python
- NLP
- NLTK
- TF-IDF
- Multinomial Naive Bayes
- Scikit-learn
- Streamlit

**Features:**
- Email text input
- Text preprocessing
- Spam classification
- Probability display
""")

st.sidebar.divider()

st.sidebar.info(
    "This project uses Natural Language Processing "
    "to classify emails as Spam or Not Spam."
)