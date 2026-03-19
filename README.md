# 📧 Email/SMS Spam Detection using Machine Learning

## 🚀 Project Overview

This project is a **Machine Learning-based Spam Detection System** that
classifies messages as **Spam** or **Not Spam (Ham)**. It uses NLP
techniques and achieves **97% accuracy with 100% precision**, ensuring
reliable spam detection without false positives.

------------------------------------------------------------------------

## 🎯 Objective

-   Automatically detect spam messages\
-   Reduce unwanted or malicious communication\
-   Build a real-time prediction system using Streamlit

------------------------------------------------------------------------

## 📊 Performance Metrics

-   Accuracy: **97%**\
-   Precision: **100%**\
-   Recall: High\
-   F1-Score: Balanced

> 100% Precision means every predicted spam message is actually spam.

------------------------------------------------------------------------

## 🧠 Technologies Used

-   Python 3.8+
-   Scikit-learn
-   Pandas & NumPy
-   NLTK
-   Streamlit

------------------------------------------------------------------------

## 🔍 Machine Learning Workflow

### 1. Data Preprocessing

-   Lowercasing\
-   Removing punctuation\
-   Stopword removal\
-   Tokenization\
-   Stemming

### 2. Feature Extraction

-   TF-IDF Vectorization

### 3. Model Training

-   Naive Bayes Classifier(Multinomial Naive Bayes Classifier)

### 4. Evaluation

-   Accuracy, Precision

------------------------------------------------------------------------

## 💻 How to Run

``` bash
git clone https://github.com/your-username/spam-detection.git
cd spam-detection
python -m venv spamEnv
spamEnv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

------------------------------------------------------------------------

## 🖥️ Features

-   High precision (no false positives)\
-   Real-time prediction\
-   Simple UI using Streamlit

------------------------------------------------------------------------

## ⚠️ Limitations

-   Depends on dataset quality\
-   May miss complex spam patterns

------------------------------------------------------------------------

## 🔮 Future Improvements

-   Deep Learning models (LSTM, BERT)\
-   Multilingual support\
-   Cloud deployment

------------------------------------------------------------------------

## 👨‍💻 Author

Biswajit Adak

------------------------------------------------------------------------

## ⭐ Conclusion

This project shows how Machine Learning and NLP can effectively detect
spam messages with high accuracy and perfect precision.
