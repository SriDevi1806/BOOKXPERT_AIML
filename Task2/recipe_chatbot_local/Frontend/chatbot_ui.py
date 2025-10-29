import streamlit as st
import requests

st.set_page_config(page_title="Local LLM Recipe Chatbot", page_icon="🍳")

st.title("🍳 Local LLM Recipe Chatbot")
st.write("Enter ingredients, and I'll suggest a matching recipe!")

user_input = st.text_input("Ingredients (e.g., Egg, Onion, Tomato)")

if st.button("Get Recipe"):
    if not user_input.strip():
        st.warning("Please enter some ingredients first.")
    else:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/get_recipe",
                json={"ingredients": user_input}
            )

            if response.status_code == 200:
                data = response.json()
                recipe = data["best_match"]
                st.success(f"🥘 **Recipe Found:** {recipe['name']}")
                st.write(f"**Ingredients:** {', '.join(recipe['ingredients'])}")
                st.write(f"**Instructions:** {recipe['instructions']}")
                st.caption(f"Similarity Score: {data['similarity_score']}")
            else:
                st.error("Error fetching recipe. Please try again.")
        except Exception as e:
            st.error(f"❌ Connection Error: {e}")
