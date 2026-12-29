
# AI Internship — Daily Learning Diary

## Day 1 — 28 December 2026

### What I learned
- Installed Python 3.14.11.
- Set up Visual Studio Code for Python development.
- Learned about Python virtual environments.
- Learned how to install Python libraries using pip.
- Learned about Gemini and Groq API keys.
- Understood how environment variables work.
- Learned how Git and GitHub help track project progress.
- Created a Trello board to manage internship tasks.

### What I built
- Set up the AI internship project environment.
- Created a Python virtual environment.
- Installed the required Python libraries.
- Created a .env file for API credentials.
- Updated .gitignore to protect sensitive information.

### Problems faced
- Initially, Python was not installed.
- Needed help configuring the VS Code terminal.
- Learned how to resolve the initial setup issues.

### What I plan to do next
- Test the Gemini API connection.
- Write my first Python program.
- Begin developing the Notes Summarizer.

## Day 1 — Gemini API Experiments

### Experiment 1: Same question twice
- Asked Gemini to explain what an API is twice.
- Both responses explained the same concept.
- However, the wording, examples and explanations were different.
- Learned that AI responses can vary even with identical prompts.

### Experiment 2: Hindi response
- Asked Gemini to explain APIs in Hindi.
- Gemini successfully responded in Hindi.
- It used programming examples and a restaurant analogy.
- Learned that prompts can control the language of responses.

### Experiment 3: Table format
- Asked Gemini to explain APIs using a table with three columns: Concept, Explanation and Example.
- Gemini successfully followed the requested structure.
- Learned that prompts can control the format and organisation of responses.

### Experiment 4: Exactly 20 words
- Asked Gemini to explain an API in exactly 20 words.
- The response contained only 19 words.
- Learned that AI models may not always follow strict instructions accurately.

### Experiment 5: Testing hallucination
- Asked Gemini for the exact date of my college's next semester examination.
- Gemini admitted that it did not know my college or its academic calendar.
- Repeated the question and received a similar response.
- Gemini did not invent an examination date in this experiment.
- Learned that AI models can acknowledge missing information, but their answers should still be verified.

### Key Learnings
- Successfully connected Python to the Gemini API.
- Learned how prompts influence AI responses.
- Observed differences in language, formatting and word limits.
- Understood the concept of AI hallucination.
- Learned the importance of checking AI-generated information.

### Day 2: Prompt Engineering Mini Experiment

I tested three different prompt versions using Gemini to understand how prompt instructions affect the output.

**Version A – Basic Prompt ("Summarise this")**
- Attempt 1: Invalid JSON.
- Attempt 2: Invalid JSON.
- Attempt 3: Invalid JSON.
- Observation: Gemini returned normal text summaries instead of JSON because no specific output format was requested.

**Version B – JSON Rules**
- Attempt 1: Valid JSON.
- Attempt 2: Valid JSON.
- Attempt 3: Valid JSON.
- Observation: All three responses contained the required `summary` and `key_terms` fields. Explicit JSON instructions helped produce structured output.

**Version C – JSON Rules + Example**
- Attempt 1: Valid JSON.
- Attempt 2: Valid JSON.
- Attempt 3: Valid JSON.
- Observation: All three responses followed the given JSON structure. Providing an example helped demonstrate the expected output format.

**Conclusion:**

Version B and Version C both produced valid JSON in all three attempts. Version A produced no valid JSON responses.

This experiment showed that clear instructions and examples help control AI output. JSON formatting makes it easier for Python programs to process the model's responses.

## Day 3: My First Web Page with Streamlit

### Objective
Build a simple web application using Streamlit that accepts a question from the user, sends it to Gemini AI, and displays the generated answer.

### 1. What I Learned

Streamlit is a Python framework used to create interactive web applications without needing HTML, CSS, or JavaScript.

I learned about the following Streamlit commands:

- `st.title()` – Displays the main heading.
- `st.text_area()` – Creates a text box for user input.
- `st.selectbox()` – Creates a dropdown menu.
- `st.button()` – Creates a clickable button.
- `st.slider()` – Allows users to select a numerical value.
- `st.spinner()` – Displays a loading message while processing.
- `st.write()` – Displays text or output.
- `st.error()` – Displays an error message.
- `st.caption()` – Displays small supporting text.
- `st.subheader()` – Displays a section heading.

### 2. Application Created

Created the file:

`week1_summarizer/ask_ai.py`

The application includes:

- A heading: "Ask the AI".
- A text area where users can enter questions.
- A character counter.
- A dropdown to select the answer style:
  - Simple
  - Detailed
  - Bullet points
- A slider to control the maximum word limit (20–200 words).
- A button to submit questions.
- A loading spinner while Gemini generates the answer.
- An answer section to display the response.

### 3. Running the Application

Used the following command in the terminal:

`streamlit run week1_summarizer/ask_ai.py`

The application opened in the browser at:

`http://localhost:8501`

### 4. Experiments Performed

**Experiment 1: Empty Input Validation**

Clicked the "Get answer" button without entering a question.

Result: The application displayed:

`Please type a question first.`

This confirmed that `st.error()` and the `if not question.strip()` condition work correctly.

**Experiment 2: Maximum Word Slider**

Added a slider using:

`st.slider("Max words", 20, 200, 80)`

Passed the selected word limit into the Gemini prompt.

Result: The user can control the approximate length of the AI-generated answer.

**Experiment 3: Invalid API Key**

Temporarily replaced the valid Gemini API key with an incorrect key in the `.env` file.

Result: The application returned a `401 UNAUTHENTICATED` error with the message:

`API key not valid. Please pass a valid API key.`

The traceback identified line 46 of `ask_ai.py`, where `client.models.generate_content()` sends the request.

This helped me understand how API authentication errors appear and how to identify their cause.

### 5. Important Concept: How Streamlit Works

Streamlit reruns the Python script from top to bottom whenever a user interacts with the application.

For example, clicking a button or changing a slider triggers a rerun.

### 6. Key Takeaways

- Learned how to build a basic interactive web application using Python and Streamlit.
- Connected a web application to the Gemini API.
- Learned how to collect and process user input.
- Understood dropdowns, buttons, sliders, and loading indicators.
- Implemented basic input validation.
- Learned how to identify an API authentication error using a traceback.
- Understood Streamlit's script rerun behaviour.

### Day 3 Outcome

Successfully created my first AI-powered web application using Streamlit. The application accepts user questions, allows custom answer styles and word limits, and displays

## Day 4 – Notes Summarizer

### Objective
Built a Streamlit application that summarises lecture notes and generates interactive quizzes using Gemini.

### Features Implemented
- Accepts pasted text as input.
- Supports PDF uploads.
- Extracts text from PDF files using pypdf.
- Generates summaries of maximum five sentences.
- Extracts up to eight key terms.
- Generates 3–10 multiple-choice questions.
- Allows users to attempt quizzes.
- Calculates quiz scores.

### Concepts Learned
- Reading PDF files using PdfReader.
- Extracting text from PDF pages.
- Creating reusable Python functions.
- Generating structured JSON responses.
- Using Streamlit radio buttons, sliders and file uploaders.
- Using st.session_state to preserve results across reruns.
- Calculating quiz scores using Python.

### Testing
- Tested the application using pasted database normalisation notes.
- Successfully generated a summary, key terms and five MCQs.
- Attempted the quiz and calculated the score.
- Tested the application using an uploaded PDF.
- Successfully generated a summary and quiz from the PDF.

### Outcome
Successfully developed a Notes Summarizer application that accepts both text and PDF inputs and generates summaries, key terms and interactive quizzes.