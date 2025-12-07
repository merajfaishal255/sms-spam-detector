# 📧 SMS Spam Detector

### A Machine Learning Web App built with Python & Streamlit

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-ff4b4b)
![Scikit-Learn](https://img.shields.io/badge/Library-Scikit--Learn-orange)


## 📝 Project Overview
This project is a **Machine Learning application** capable of classifying SMS messages as either **Spam** (unwanted/fake) or **Ham** (legitimate/safe). 

It uses Natural Language Processing (NLP) techniques to understand the text and the **Naive Bayes** algorithm to make predictions. The interface is built using **Streamlit** for a user-friendly experience.

## 🚀 Features
* **Real-time Analysis:** Type any message and get instant results.
* **Visual Feedback:** Clear indicators (Red for Spam, Green for Safe) with animations.
* **Simple Interface:** Clean UI designed for ease of use.
* **ML Pipeline:** Implements `CountVectorizer` and `MultinomialNB` from Scikit-Learn.

---

## 🛠️ Tech Stack
* **Language:** Python
* **Frontend:** Streamlit
* **Machine Learning:** Scikit-Learn (Multinomial Naive Bayes)
* **Data Manipulation:** Panda


## 🧠 How it Works (The Logic)
1.  **Data Processing:** The model takes raw text data.
2.  **Vectorization:** It uses `CountVectorizer` to convert text into numerical data (token counts).
3.  **Prediction:** The **Multinomial Naive Bayes** classifier calculates the probability of the message being Spam based on keywords (e.g., "Free", "Win", "Urgent").


## 👨‍💻 Developer 
[Faishal Meraj](https://github.com/merajfaishal255)  


