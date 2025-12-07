import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# 1. Page Configuration
st.set_page_config(page_title="📧 Spam Detector", page_icon="🚫")

# 2. Header and Developer Credit
st.title("🚫 SMS Spam Detector")
st.markdown("### Developed by: [Faishal Meraj](https://github.com/merajfaishal255)")
st.write("This App uses Machine Learning to check if a message is Spam or Safe.")

# 3. Build the Machine Learning Model (Hidden from user)
# We create a small dataset here for training
data = {
    'text': [
        "Win a free iPhone now", "Call me later", "Congratulations you won lottery", 
        "Meeting at 5 pm", "Free money just click here", "Can we go for lunch?", 
        "Limited time offer apply now", "Hey how are you?", "You have a refund waiting", 
        "Don't forget the milk", "Urgent! Your account is locked", "See you tomorrow",
        "Win cash prize", "Happy birthday my friend", "Click this link for crypto"
    ],
    'label': [
        "Spam", "Ham", "Spam", 
        "Ham", "Spam", "Ham", 
        "Spam", "Ham", "Spam", 
        "Ham", "Spam", "Ham",
        "Spam", "Ham", "Spam"
    ]
}

# Train the model
df = pd.DataFrame(data)
model = make_pipeline(CountVectorizer(), MultinomialNB())
model.fit(df['text'], df['label'])

# 4. Input Field
user_input = st.text_area("Enter the SMS text to check:", height=100)

# 5. Prediction Logic
if st.button("Check Message"):
    if user_input:
        # Predict
        prediction = model.predict([user_input])[0]
        
        st.markdown("---")
        if prediction == "Spam":
            st.error("🚨 Result: **This is a SPAM Message!**")
            st.warning("Be careful, do not click links in this message.")
        else:
            st.success("✅ Result: **This is a Safe (Ham) Message.**")
            st.balloons()
    else:
        st.write("Please type a message first.")

# 6. Sidebar info
with st.sidebar:
    st.info("How it works?")
    st.write("This app uses the **Naive Bayes** algorithm. It learns from keywords like 'Win', 'Free', 'Urgent' to detect spam.")
