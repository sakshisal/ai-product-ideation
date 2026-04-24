import streamlit as st
import requests

st.set_page_config(page_title="AI Product Ideation", layout="centered")

st.title("🚀 AI Product Ideation Platform")

idea = st.text_input("💡 Enter your product idea")

if st.button("Generate"):
    if idea.strip() == "":
        st.warning("Please enter an idea")
    else:
        with st.spinner("Generating..."):
            res = requests.post(
                "http://127.0.0.1:8000/generate",
                json={"idea": idea}
            )

            data = res.json()

            st.subheader("📊 Market Insights")
            for c in data["context"]:
                st.write("•", c)

            st.subheader("🧠 Product Idea")
            st.text(data["description"])

            st.subheader("🎨 Generated Image")
            st.image(data["image"])

            # 🔥 Download Button
            with open(data["image"], "rb") as file:
                st.download_button(
                    label="📥 Download Image",
                    data=file,
                    file_name="product.png",
                    mime="image/png"
                )