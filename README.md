
# 📧 Smart Email Priority Classifier

## 📌 Project Overview

Smart Email Priority Classifier is an AI-powered application that automatically analyzes and classifies emails using Machine Learning and Natural Language Processing (NLP).

The system identifies important, normal, and spam emails, categorizes messages into work, personal, and education, and predicts their priority levels.

## 🎯 Objectives

- Automatically classify emails.
- Detect spam messages.
- Identify important and normal emails.
- Categorize emails based on their content.
- Predict email priority levels.
- Provide an interactive dashboard.

## 🚀 Features

- Important Email Detection
- Normal Email Detection
- Spam Email Detection
- Work, Personal and Education Categorization
- High, Medium and Low Priority Prediction
- Machine Learning Prediction Confidence
- Email Text Input
- Email File Upload
- Interactive Streamlit Dashboard
- Dashboard Analytics

## 🛠️ Technologies Used

- Python
- Machine Learning
- Natural Language Processing (NLP)
- Scikit-learn
- Pandas
- NumPy
- NLTK
- Streamlit
- TF-IDF Vectorizer
- Naive Bayes Algorithm

## 📂 Project Structure

```text
Smart-Email-Priority-Classifier/
│
├── dataset/
│   └── emails.csv
│
├── model/
│   └── email_classifier.pkl
│
├── app.py
├── train_model.py
├── preprocess.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Step 1: Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open Project Folder

```bash
cd Smart-Email-Priority-Classifier
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Train Machine Learning Models

```bash
python train_model.py
```

### Step 7: Run Application

```bash
streamlit run app.py
```

## 🧠 Machine Learning Approach

The project uses:

1. Text preprocessing for email cleaning.
2. TF-IDF for text feature extraction.
3. Multinomial Naive Bayes for classification.
4. Separate models for email type, category and priority.

## 📊 Prediction Categories

| Feature | Classes |
|---|---|
| Email Type | Important, Normal, Spam |
| Category | Work, Personal, Education |
| Priority | High, Medium, Low |

## 🔮 Future Improvements

- Gmail API integration.
- Larger real-world email dataset.
- Advanced spam detection.
- Email notification system.
- Improved machine learning accuracy.
- User authentication.

## 👨‍💻 Author

**Aditya Patil**

B.Tech – Artificial Intelligence and Data Science

## 📄 License

This project is developed for educational and learning purposes.
