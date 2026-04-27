import streamlit as st
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Page settings
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="centered"
)

# Sidebar
st.sidebar.title("About")
st.sidebar.info(
    "This app detects whether a news article is REAL or FAKE using Machine Learning.\n\n"
    "Model: Logistic Regression\n"
    "Vectorizer: TF-IDF"
)

# Main UI
st.title("📰 Fake News Detector")
st.write("Enter a news article below to check if it is real or fake.")

# Input
user_input = st.text_area("News Content", height=250)

# Button
if st.button("Analyze News"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter some text!")
    else:
        # Transform text
        vector = vectorizer.transform([user_input])

        # Predict
        prediction = model.predict(vector)[0]
        probability = model.predict_proba(vector)[0]

        confidence = round(max(probability) * 100, 2)

        # Show result
        if prediction == 1:
            st.success(f"✅ REAL NEWS ({confidence}% confidence)")
        else:
            st.error(f"❌ FAKE NEWS ({confidence}% confidence)")

# Footer
st.markdown("---")
st.caption("Made with ❤️ using Streamlit")