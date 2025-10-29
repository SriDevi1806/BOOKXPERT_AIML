import streamlit as st
from name_matcher import fuzzy_match

st.set_page_config(page_title="AI Name Matcher", page_icon="🔍", layout="centered")

st.title("🔠 AI Name Matcher")
st.write("Enter a name to find its closest matches using AI/ML similarity techniques.")

input_name = st.text_input("Enter Name")

if st.button("Find Matches"):
    if input_name.strip():
        results = fuzzy_match(input_name, [
            "Geetha", "Gita", "Gitu", "Geeta", "Githa", "Sita", "Seetha", "Sheetal",
            "Sunita", "Suneetha", "Anita", "Anitha", "Deepa", "Deepika", "Deepti",
            "Diya", "Divya", "Devika", "Diksha", "Dipti", "Rita", "Reeta", "Ritu",
            "Rajita", "Rachita", "Meeta", "Mita", "Mithila", "Nita", "Nitha"
        ])
        
        st.success(f"✅ Best Match: {results[0][0]} (Score: {results[0][1]:.2f})")
        st.write("### 🔹 Top 5 Matches")
        for name, score, _ in results:
            st.write(f"{name} → **{score:.2f}**")
    else:
        st.warning("Please enter a valid name.")
