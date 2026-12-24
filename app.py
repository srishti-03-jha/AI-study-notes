import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="AI Study Notes Generator",
    page_icon="📚"
)

# App heading
st.title("📚 AI Study Notes Generator")
st.write("Generate smart study notes using Generative AI!")

# Gemini API Key
api_key = st.text_input(
    "Enter your Gemini API Key",
    type="password"
)

# User input
topic = st.text_input(
    "Enter your Study Topic",
    placeholder="Example: Business Analytics"
)

level = st.selectbox(
    "Select Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

# Generate notes
if st.button("✨ Generate Notes"):

    if not api_key or not topic:
        st.warning("Please enter API Key and Topic.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = f"""
            Create study notes on {topic}.

            Difficulty: {level}

            Include:
            1. Introduction
            2. Simple Explanation
            3. Important Points
            4. Real Life Examples
            5. Five Practice Questions

            Use simple English.
            """

            with st.spinner("Generating notes..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                )

            st.success("Notes Generated Successfully!")

            st.subheader("📖 Your Study Notes")
            st.markdown(response.text)

        except Exception as e:
            st.error(f"Error: {e}")

st.write("---")
st.caption("Made with Python, Streamlit and Gemini AI")