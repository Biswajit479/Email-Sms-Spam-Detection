import streamlit as st
import pickle
import nltk
nltk.download('punkt')
from nltk.corpus import stopwords
nltk.download('stopwords')
import string
from nltk.stem import PorterStemmer

ps = PorterStemmer()

def text_preprocessing(text):
    lower_text = text.lower()
    
    # tokenize the senetence
    token_text = nltk.word_tokenize(lower_text)
    
    # removed stopwords and punctuation
    rmv_stword_punk = []
    for word in token_text:
        if word not in stopwords.words('english') and word not in string.punctuation:
            rmv_stword_punk.append(word)
            
    # apply stemming
    stem = []
    for i in rmv_stword_punk:
        stem.append(ps.stem(i))
        
    return " ".join(stem)

tf_idf = pickle.load(open(r'notebook implementation\\vectorizer.pkl', 'rb'))
model = pickle.load(open(r'notebook implementation\\model.pkl', 'rb'))

st.title("Email/Sms Spam Classifier") # title of the page

input_text = st.text_area("Enter your Email/Sms") # input text

if st.button('predict'):
    # 1. preprocess the text:- lower case, tokenize, rmove stopwords and punctuation and stemming
    transformed_text = text_preprocessing(input_text)
        
    # 2. vectorized the text
    vector_input = tf_idf.transform([transformed_text])

    # 3. predict
    result = model.predict(vector_input)[0]
    
    # 4. Display
    if result == 1:
        st.header("Spam")
    else:
        st.header("Not Spam/Ham")