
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