# 📧 Email Spam Detection Using NLP and Machine Learning
# 📧 Email Spam Detection Using NLP and Machine Learning

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-00897B?style=flat)
![NLP](https://img.shields.io/badge/NLP-512DA8?style=flat)
![NLTK](https://img.shields.io/badge/NLTK-154734?style=flat)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=flat&logo=scikitlearn&logoColor=white)
![TF-IDF](https://img.shields.io/badge/TF--IDF-0078D4?style=flat)
![Naive Bayes](https://img.shields.io/badge/Naive%20Bayes-6A1B9A?style=flat)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)

Machine Learning-powered email classification system designed to identify spam and legitimate emails using Natural Language Processing.

---

## 🚀 Live Demo

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](YOUR_STREAMLIT_APP_URL)

[Launch Email Spam Detection App](YOUR_STREAMLIT_APP_URL)

---

## 📌 Project Overview

Email Spam Detection is a Machine Learning mini project developed using Natural Language Processing (NLP) to classify email messages as **Spam** or **Not Spam (Ham)**.

The application processes email content using NLP techniques, converts text into numerical features using TF-IDF, and predicts the email category using a trained classification model.

An interactive web application is developed using Streamlit to demonstrate the complete NLP workflow.

---

## 🎯 Project Objectives

- Understand Natural Language Processing fundamentals.
- Perform text cleaning and preprocessing.
- Convert textual data into numerical features.
- Classify emails using Machine Learning.
- Visualize NLP preprocessing results.
- Deploy a trained model using Streamlit.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NLTK | Natural Language Processing |
| Regular Expressions | Text cleaning |
| Scikit-learn | Machine Learning |
| TF-IDF | Feature extraction |
| Multinomial Naive Bayes | Email classification |
| Joblib | Model serialization |
| Streamlit | Web application |

---

## 🧠 NLP Concepts Implemented

- Text Cleaning
- Tokenization
- Stop Word Removal
- Stemming
- Lemmatization
- TF-IDF Vectorization
- Text Classification

---

## ⚙️ Project Workflow

```mermaid
flowchart TD
    A[Email Input] --> B[Text Cleaning]
    B --> C[Tokenization]
    C --> D[Stop Word Removal]
    D --> E[Stemming]
    E --> F[TF-IDF Vectorization]
    F --> G[Naive Bayes Classification]
    G --> H{Prediction}
    H --> I[Spam]
    H --> J[Not Spam]
    I --> K[Model Confidence Score]
    J --> K

    style A fill:#1565C0,color:#fff
    style F fill:#6A1B9A,color:#fff
    style G fill:#EF6C00,color:#fff
    style I fill:#C62828,color:#fff
    style J fill:#2E7D32,color:#fff
    style K fill:#00838F,color:#fff
```

> Lemmatization is demonstrated separately for educational purposes. Stemming is used in the classification workflow.

---

## 📂 Project Structure

```text
email_spam_detection/
│
├── app.py
├── email_spam_model.pkl
├── requirements.txt
└── README.md
```

| File | Description |
|---|---|
| app.py | Complete Streamlit application and NLP preprocessing |
| email_spam_model.pkl | Trained model, TF-IDF vectorizer and stop words |
| requirements.txt | Required Python dependencies |
| README.md | Project documentation |

---

## 🚀 Features

- Interactive email input.
- Step-by-step NLP preprocessing.
- Tokenization and stop word visualization.
- Stemming and lemmatization results.
- TF-IDF feature visualization.
- Spam and non-spam classification.
- Model confidence score.
- Pre-trained model integration.
- Streamlit-based user interface.

---

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/pravina6/email_spam_detection.git
```

### Step 2: Navigate to the Project Folder

```bash
## 🚀 Live Demo

[Launch Email Spam Detection App](https://emailspamdetection-asr4ecmqf7vkk6ytjddlyw.streamlit.app/)

## 📌 Project Overview

Email Spam Detection is a Machine Learning mini project developed using Natural Language Processing (NLP) to classify email messages as **Spam** or **Not Spam (Ham)**.

The application processes email content using NLP techniques, converts text into numerical features using TF-IDF, and predicts the email category using a trained classification model.

An interactive web application is developed using Streamlit to demonstrate the complete NLP workflow.

## 🎯 Project Objectives

- Understand Natural Language Processing fundamentals.
- Perform text cleaning and preprocessing.
- Convert textual data into numerical features.
- Classify emails using Machine Learning.
- Visualize NLP preprocessing results.
- Deploy a trained model using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NLTK | Natural Language Processing |
| Regular Expressions | Text cleaning |
| Scikit-learn | Machine Learning |
| TF-IDF | Feature extraction |
| Multinomial Naive Bayes | Email classification |
| Joblib | Model serialization |
| Streamlit | Web application |

## 🧠 NLP Concepts Implemented

1. Text Cleaning
2. Tokenization
3. Stop Word Removal
4. Stemming
5. Lemmatization
6. TF-IDF Vectorization
7. Text Classification

## ⚙️ Project Workflow

```text
Email Input
    ↓
Text Cleaning
    ↓
Tokenization
    ↓
Stop Word Removal
    ↓
Stemming
    ↓
TF-IDF Vectorization
    ↓
Naive Bayes Classification
    ↓
Spam / Not Spam
    ↓
Model Confidence Score
```

Lemmatization is demonstrated separately for educational purposes. Stemming is used in the classification workflow.

## 📂 Project Structure

```text
email_spam_detection/
│
├── app.py
├── email_spam_model.pkl
├── requirements.txt
└── README.md
```

| File | Description |
|---|---|
| app.py | Complete Streamlit application and NLP preprocessing |
| email_spam_model.pkl | Trained model, TF-IDF vectorizer and stop words |
| requirements.txt | Required Python dependencies |
| README.md | Project documentation |

## 🚀 Features

- Interactive email input.
- Step-by-step NLP preprocessing.
- Tokenization and stop word visualization.
- Stemming and lemmatization results.
- TF-IDF feature visualization.
- Spam and non-spam classification.
- Model confidence score.
- Pre-trained model integration.
- Streamlit-based user interface.

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/pravina6/email_spam_detection.git
```

### Step 2: Navigate to the Project Folder

```bash
cd email_spam_detection
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Open in Browser

```text
http://localhost:8501
```

## 🧪 Sample Input and Expected Output

### Spam Email

**Input:**

Congratulations! You have won a free cash prize. Claim your reward now.

**Expected Output:** Spam

### Non-Spam Email

**Input:**

Please attend tomorrow's meeting and submit your project report.

**Expected Output:** Not Spam

## 📊 Dataset and Model

The model is trained using a small synthetic dataset containing 20 labelled spam and non-spam emails.

The trained classifier, TF-IDF vectorizer and stop words are stored in `email_spam_model.pkl`.

The saved model allows the application to make predictions without retraining every time.

This project is intended for educational purposes. Its real-world classification accuracy has not been established.

## ☁️ Streamlit Deployment

1. Upload the project files to GitHub.
2. Visit https://share.streamlit.io/
3. Connect your GitHub account.
4. Select the email_spam_detection repository.
5. Select the main branch.
6. Set the main file path to app.py.
7. Click Deploy.

## 📈 Future Enhancements

- Train the model using a larger real-world email dataset.
- Compare multiple Machine Learning algorithms.
- Add phishing email detection.
- Support email file uploads.
- Implement multilingual spam detection.
- Evaluate performance using precision, recall, F1-score and confusion matrix.

## 📚 Learning Outcomes

Through this project, I gained practical knowledge of:

- Natural Language Processing
- Text preprocessing
- Feature extraction
- Machine Learning classification
- Model serialization and deserialization
- Streamlit application development
- GitHub version control
- Model deployment.

## 🔗 GitHub Repository

https://github.com/pravina6/email_spam_detection


---

**Natural Language Processing | Machine Learning | Python | Streamlit**
