# AI Resume Tailor

The AI Resume Tailor is a simple, lightweight web application designed to help job seekers quickly customize their resumes to match specific job descriptions. 

By leveraging the power of Google's Gemini AI, the application analyzes a target job description, compares it against the user's existing resume, and dynamically generates a perfectly formatted Microsoft Word (.docx) document highlighting the most relevant skills and experiences.

## 🏗️ Project Architecture

The application is built using a simple, modular architecture relying on standard Python libraries and Google products. It consists of four main components:

1. **Frontend UI (`app.py`)**: Built with **Streamlit**. It provides a clean, intuitive web interface where users can upload their current resume (PDF or DOCX), paste a job description, and download the final tailored resume. Streamlit handles all the complex web routing and UI rendering behind the scenes.
2. **Document Parser (`resume_parser.py`)**: Responsible for reading the user's uploaded resume. It uses `pypdf` to extract text from PDF files and `python-docx` to extract text from Word documents.
3. **AI Agent (`ai_agent.py`)**: The brain of the application. It uses the **Google Gemini API** (`google-generativeai`). It sends the parsed resume and the job description to Gemini with a highly specific system prompt. Gemini acts as an expert career coach, identifying matching skills, strictly rewriting experience bullet points (using the ACTION VERB + TASK + OUTCOME formula), and outputting the tailored data strictly as structured JSON.
4. **Document Generator (`doc_generator.py`)**: The builder. It takes the structured JSON data returned by the AI Agent and uses `python-docx` to dynamically construct a beautifully formatted Microsoft Word document from scratch. It applies specific styling, bold headers, tab alignments, and pipe (`|`) delimiters to ensure the final resume looks professional and matches the desired template.

---

## 🚀 How to Build This Application from Scratch

Follow these simple steps to recreate this project on your own computer:
### Prerequisites: Git, Python, VS Code, Google Gemini API Key 

### Step 1: Set Up Your Project Folder
1. Create a new folder on your computer (e.g., `Myresume-App`).
2. Open this folder in your favorite code editor (like VS Code).

### Step 2: Create a Virtual Environment
A virtual environment keeps your project's dependencies separate from other Python projects.
1. Open your terminal inside the project folder.
2. Run this command to create the environment: 
   ```bash
   python -m venv venv
   ```
3. Activate the environment:
   - On **Windows**: `.\venv\Scripts\activate`   NOTE: Make sure to run as an Admin otherwise might throw an error
   - On **Mac/Linux**: `source venv/bin/activate`

### Step 3: Install Required Libraries
We need to install the tools that make this app work.
1. Create a file named `requirements.txt` and paste in the following:
   ```text
   streamlit
   google-generativeai
   python-docx
   pypdf
   python-dotenv
   ```
2. In your active terminal, run: 
   ```bash
   pip install -r requirements.txt
   ```

### Step 4: Write the Code
Create the four Python files exactly as they are structured in this project:
1. **`resume_parser.py`**: Write functions to extract text from PDFs and DOCX using `pypdf` and `docx`.
2. **`ai_agent.py`**: Import the Gemini API, define the strict JSON schema, and write the prompt instructing Gemini how to rewrite the resume.
3. **`doc_generator.py`**: Use `python-docx` to read the JSON and incrementally build paragraphs, headers, and bullet points.
4. **`app.py`**: Import `streamlit` and the functions from the other three files to tie everything together into a web page with a file uploader and a download button.

### Step 5: Get a Google Gemini API Key
1. Go to **Google AI Studio** (https://aistudio.google.com) and sign in with your Google account.
2. Click "Get API Key" and create a new key. Keep this secret!

### Step 6: Run the Application
1. In your terminal (with the virtual environment still activated), run:
   ```bash
   streamlit run app.py
   ```
2. The app will open in your web browser. Paste your API key into the app, upload your resume, paste a job description, and click generate!
