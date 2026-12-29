import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.5-flash-lite"

# Page heading
st.title("Ask the AI")
st.caption("A tiny app that sends your question to Gemini.")

# Question input
question = st.text_area("Your question", height=120)

# Character counter
st.caption(f"{len(question)} characters")

# Answer style dropdown
style = st.selectbox(
    "Answer style",
    ["Simple", "Detailed", "Bullet points"]
)

# Maximum word slider
max_words = st.slider("Max words", 20, 200, 80)

# Get answer button
if st.button("Get answer"):

    if not question.strip():
        st.error("Please type a question first.")

    else:
        prompt = f"""Answer this question.
Style: {style}.
Keep your answer within approximately {max_words} words.

Question: {question}"""

        with st.spinner("Thinking..."):
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

        st.subheader("Answer")
        st.write(response.text)