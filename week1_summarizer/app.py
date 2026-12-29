import os, json
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pypdf import PdfReader

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.5-flash-lite"
MAX_CHARS = 30000


def read_pdf(file):
    reader = PdfReader(file)
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def summarise(notes, n_questions):
    prompt = f"""You are a study assistant. Use ONLY the notes below.
Return JSON with keys: summary (max 5 sentences), key_terms (max 8),
quiz (exactly {n_questions} items, each with question, options (4 strings),
and answer, which must be exactly one of the options).

Notes:
{notes[:MAX_CHARS]}"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        ),
    )

    return json.loads(response.text)


st.title("Notes Summarizer")

mode = st.radio(
    "Input",
    ["Paste text", "Upload PDF"],
    horizontal=True
)

if mode == "Paste text":
    notes = st.text_area("Paste your notes", height=200)

else:
    uploaded = st.file_uploader("Upload a PDF", type="pdf")
    notes = read_pdf(uploaded) if uploaded else ""

n = st.slider("Number of quiz questions", 3, 10, 5)

if st.button("Summarise"):

    if not notes.strip():
        st.error("No text found. Paste notes or upload a text-based PDF.")

    else:
        with st.spinner("Reading your notes..."):
            st.session_state["result"] = summarise(notes, n)


result = st.session_state.get("result")

if result:
    st.subheader("Summary")
    st.write(result["summary"])

    st.write("**Key terms:** " + ", ".join(result["key_terms"]))

    st.subheader("Quiz")

    picks = []

    for i, q in enumerate(result["quiz"]):
        picks.append(
            st.radio(
                f"{i+1}. {q['question']}",
                q["options"],
                index=None,
                key=f"q{i}"
            )
        )

    if st.button("Check my answers"):
        score = sum(
            p == q["answer"]
            for p, q in zip(picks, result["quiz"])
        )

        st.success(f"Score: {score} / {len(result['quiz'])}")