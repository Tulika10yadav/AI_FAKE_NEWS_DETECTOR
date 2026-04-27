# 📰 Fake News Detection System

## 📌 Overview

This project is a **Machine Learning-based Fake News Detector** that classifies news articles as **REAL or FAKE**.

It uses Natural Language Processing (NLP) techniques to analyze text and predict authenticity.

---

## 🚀 Features

* Detects whether news is **Real or Fake**
* Simple and interactive web interface
* Real-time prediction using user input
* Built using Machine Learning

---

## 🧠 Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit

---

## ⚙️ Machine Learning Model

* **Vectorization:** TF-IDF (Term Frequency - Inverse Document Frequency)
* **Algorithm:** Logistic Regression

---

## 📂 Project Structure

```
fake-news-detector/
│
├── app.py                # Streamlit web app
├── train_model.py        # Model training script
├── model.pkl             # Trained ML model
├── vectorizer.pkl        # TF-IDF vectorizer
├── requirements.txt      # Dependencies
├── Fake.csv              # Fake news dataset
├── True.csv              # Real news dataset
```

---

## ▶️ How to Run the Project

### 1. Clone the Repository

```
git clone https://github.com/your-username/fake-news-detector.git
cd fake-news-detector
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Train the Model

```
python train_model.py
```

### 4. Run the Application

```
streamlit run app.py
```

---

## 🌐 Deployment

The project can be deployed using Streamlit Cloud for public access.

---

## 📊 Dataset

* Fake.csv → Contains fake news articles
* True.csv → Contains real news articles

---

## 🎯 Use Cases

* Detect misinformation
* Educational projects
* News verification tools

---

## 🙌 Acknowledgement

This project is built for learning and demonstration purposes using Machine Learning techniques.

---

## 📌 Author

Tulika Yadav
