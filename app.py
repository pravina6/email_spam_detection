# 1. Import Libraries
# Import the tools required for NLP, prediction and the web application.
import re
from pathlib import Path
import nltk
import joblib
import streamlit as st
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# 2. Download NLTK Resources and Load Model
# Download language resources and load the trained classifier and vectorizer.
@st.cache_resource
def load_resources():
    for resource in ['punkt_tab', 'stopwords', 'wordnet']:
        nltk.download(resource, quiet=True)
    saved = joblib.load(Path(__file__).with_name('email_spam_model.pkl'))
    return saved

saved = load_resources()
model = saved['model']
vectorizer = saved['vectorizer']
stop_words = saved['stop_words']
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

# 3. Create Streamlit Application and Get Email Input
# Accept email text from the user.
st.title('Email Spam Detection')
st.write('Detect spam using Natural Language Processing and Machine Learning.')
email = st.text_area('Enter Email Content')

if st.button('Predict Email'):
    if not email.strip():
        st.warning('Please enter an email.')
        st.stop()

    # 4. Text Cleaning
    # Convert to lowercase and replace special characters with spaces.
    cleaned_text = re.sub(r'[^a-zA-Z0-9]', ' ', email.lower())
    st.subheader('Step 4: Text Cleaning')
    st.write(cleaned_text)

    # 5. Tokenization
    # Split the cleaned text into individual words.
    tokens = word_tokenize(cleaned_text, preserve_line=True)
    st.subheader('Step 5: Tokenization')
    st.write(tokens)

    # 6. Stop Word Removal
    # Remove common words using the same stop words used during training.
    filtered_words = [word for word in tokens if word not in stop_words]
    st.subheader('Step 6: Stop Word Removal')
    st.write(filtered_words)

    # 7. Stemming
    # Reduce words to their stem forms for classification.
    stemmed_words = [stemmer.stem(word) for word in filtered_words]
    st.subheader('Step 7: Stemming')
    st.write(stemmed_words)

    # 8. Lemmatization
    # Demonstrate dictionary base forms separately from stemming.
    st.subheader('Step 8: Lemmatization')
    try:
        lemmatized_words = [lemmatizer.lemmatize(word, pos='v') for word in filtered_words]
        st.write(lemmatized_words)
    except LookupError:
        st.warning('WordNet is unavailable. Prediction can still continue.')

    # 9. TF-IDF Vectorization
    # Join stemmed words and convert them to numerical features.
    processed_text = ' '.join(stemmed_words)
    st.subheader('Step 9: TF-IDF Vectorization')
    st.write('Processed text:', processed_text)
    email_vector = vectorizer.transform([processed_text])
    features = vectorizer.get_feature_names_out()
    st.write('Nonzero TF-IDF features:', {features[i]: round(float(v), 3) for i, v in zip(email_vector.indices, email_vector.data)})
    if email_vector.nnz == 0:
        st.warning('No known model features found. Try a different email.')
        st.stop()

    # 10. Prediction and Display Result
    # Classify the email and display the model probability.
    prediction = model.predict(email_vector)[0]
    confidence = model.predict_proba(email_vector).max() * 100
    st.subheader('Step 10: Prediction')
    if prediction == 'spam':
        st.error('Predicted Email: Spam')
    else:
        st.success('Predicted Email: Not Spam')
    st.write(f'Model confidence: {confidence:.2f}%')

st.caption('Educational model trained on 20 synthetic emails; not a production spam filter.')
