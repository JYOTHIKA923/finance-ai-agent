import streamlit as st
import pandas as pd
from PIL import Image

# Import from same folder
from ocr import extract_text
from categorizer import categorize_expense
from advisor import get_advice

st.set_page_config(page_title="Finance AI Agent", layout="centered")

st.title("💰 Financial Advisor & Expense Manager")

uploaded_file = st.file_uploader("Upload Payment Screenshot", type=["png", "jpg", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)

    # ✅ FIXED LINE (no more deprecation warning)
    st.image(image, caption="Uploaded Image", width="stretch")

    st.subheader("🔍 Extracting Text...")
    text = extract_text(image)
    st.text_area("Extracted Text", text)

    st.subheader("📊 Expense Category")
    category = categorize_expense(text)
    st.success(f"Category: {category}")

    st.subheader("💡 Financial Advice")
    advice = get_advice(category)
    st.info(advice)

    # Save to CSV
    df = pd.DataFrame([[text, category]], columns=["Text", "Category"])
    df.to_csv("expenses.csv", mode='a', header=False, index=False)

    st.success("✅ Expense Saved!")