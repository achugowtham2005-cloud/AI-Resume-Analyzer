AI Resume Analyzer

An AI-powered Resume Analyzer that uses RAG, FAISS, and Google Gemini to analyze resumes, generate ATS scores, identify missing skills, provide personalized recommendations, and allow users to interact with their resume through an AI chatbot.

🚀 Features

- 📄 Upload resume
- 📊 Generate ATS score
- 🔍 Analyze resume content
- ❌ Identify missing skills
- 💡 Provide personalized recommendations
- 🤖 AI chatbot for resume-related questions
- 🧠 RAG-based resume analysis
- 🔎 FAISS vector database for similarity search
- ✨ Google Gemini for AI-powered analysis

🛠️ Technologies Used

- Python
- FastAPI
- Google Gemini
- LangChain
- RAG (Retrieval-Augmented Generation)
- FAISS
- HTML
- CSS
- JavaScript

📁 Project Structure

AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── services/
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── ats_analyzer.py
│   ├── chatbot.py
│   └── prompts.py
│
├── utils/
│   └── session_history.py
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
├── .gitignore
└── README.md

⚙️ Installation

1. Clone the repository

git clone https://github.com/achugowtham2005-cloud/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer

2. Create a virtual environment

python -m venv venv

3. Activate the virtual environment

Windows:

venv\Scripts\activate

4. Install dependencies

pip install -r requirements.txt

5. Configure the API key

Create a ".env" file in the project root:

GOOGLE_API_KEY=your_api_key_here

Never upload your ".env" file or expose your API key publicly.

▶️ Run the Application

Start the FastAPI server:

uvicorn app:app --reload

Open the application in your browser:

http://127.0.0.1:8000

🔄 How It Works

1. User uploads a resume.
2. The application extracts the resume content.
3. The document is split into smaller chunks.
4. Gemini embeddings are generated.
5. The embeddings are stored in FAISS.
6. Relevant resume information is retrieved.
7. Google Gemini analyzes the retrieved information.
8. The application provides ATS score, missing skills, recommendations, and chatbot responses.

🔐 Security

API keys and environment variables are stored in ".env" and excluded using ".gitignore".

📌 Future Improvements

- Job-description matching
- Multiple resume format support
- Resume improvement suggestions
- Job-specific ATS scoring
- User authentication
- Cloud deployment

👨‍💻 Author

Gowtham S
