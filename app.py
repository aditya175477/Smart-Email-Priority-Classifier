
import streamlit as st
import joblib
from preprocess import clean_email


# --------------------------------
# LOAD MACHINE LEARNING MODELS
# --------------------------------

models = joblib.load("model/email_classifier.pkl")

email_model = models["email_model"]
category_model = models["category_model"]
priority_model = models["priority_model"]


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Smart Email Priority Classifier",
    page_icon="📧",
    layout="wide"
)


# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fb;
}

.title {
    text-align: center;
    color: #244b8a;
    font-size: 36px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 16px;
}

.result-box {
    padding: 20px;
    border-radius: 12px;
    background-color: white;
    border: 1px solid #dddddd;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# HEADER
# --------------------------------

st.markdown(
    '<div class="title">📧 Smart Email Priority Classifier</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI Powered Email Classification System</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("📩 About Project")

st.sidebar.write(
    "An AI-powered system that automatically "
    "analyzes and classifies emails."
)

st.sidebar.subheader("Features")

st.sidebar.markdown("""
- Important Email Detection
- Normal Email Detection
- Spam Detection
- Work Email
- Personal Email
- Education Email
- Priority Prediction
- Confidence Score
""")

st.sidebar.divider()

st.sidebar.caption(
    "Developed using Python, NLP, Scikit-learn and Streamlit."
)


# --------------------------------
# EMAIL INPUT
# --------------------------------

st.subheader("📨 Enter Your Email")

email_text = st.text_area(
    "Paste your email message:",
    height=180,
    placeholder="Example: Please attend the urgent project meeting tomorrow..."
)


# --------------------------------
# ANALYZE EMAIL
# --------------------------------

if st.button("🔍 Analyze Email", use_container_width=True):

    if not email_text.strip():

        st.warning("Please enter an email message.")

    else:

        cleaned_email = clean_email(email_text)

        # Email classification
        email_prediction = email_model.predict(
            [cleaned_email]
        )[0]

        # Category prediction
        category_prediction = category_model.predict(
            [cleaned_email]
        )[0]

        # Priority prediction
        priority_prediction = priority_model.predict(
            [cleaned_email]
        )[0]

        # Confidence score for email classification
        probabilities = email_model.predict_proba(
            [cleaned_email]
        )[0]

        confidence = max(probabilities) * 100

        # Result section
        st.divider()

        st.subheader("📊 Email Analysis Results")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Email Type",
                email_prediction.upper()
            )

        with col2:
            st.metric(
                "Category",
                category_prediction.upper()
            )

        with col3:
            st.metric(
                "Priority",
                priority_prediction.upper()
            )

        st.divider()

        # Email classification result
        st.subheader("📌 Classification Details")

        if email_prediction == "important":

            st.success("⭐ This is an IMPORTANT email.")

        elif email_prediction == "normal":

            st.info("📨 This is a NORMAL email.")

        elif email_prediction == "spam":

            st.error("⚠️ Warning! This email is classified as SPAM.")

        # Category details
        st.subheader("📂 Email Category")

        if category_prediction == "work":

            st.write("💼 Work Related Email")

        elif category_prediction == "personal":

            st.write("👤 Personal Email")

        elif category_prediction == "education":

            st.write("🎓 Education Related Email")

        # Priority details
        st.subheader("🚦 Priority Level")

        if priority_prediction == "high":

            st.error("🔴 HIGH PRIORITY")

        elif priority_prediction == "medium":

            st.warning("🟡 MEDIUM PRIORITY")

        elif priority_prediction == "low":

            st.success("🟢 LOW PRIORITY")

        # Confidence
        st.subheader("🤖 Model Confidence")

        st.progress(int(confidence))

        st.write(f"Email classification confidence: {confidence:.2f}%")

        st.caption(
            "Confidence is the model's estimated probability, "
            "not a guarantee that the prediction is correct."
        )

        st.divider()

        st.success("Email analysis completed successfully!")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.markdown(
    "<center>Smart Email Priority Classifier | "
    "Python | Machine Learning | NLP | Streamlit</center>",
    unsafe_allow_html=True
)
