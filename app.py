import os
import uuid

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi import UploadFile
from fastapi import File
from fastapi import Form
from fastapi import Request

from fastapi.responses import HTMLResponse
from fastapi.responses import JSONResponse

from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from services.document_loader import load_document
from services.embeddings import create_vectorstore
from services.ats_analyzer import analyze_resume
from services.chatbot import chatbot

app = FastAPI()

UPLOAD_FOLDER = "resume_data"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

resume_context_store = {}

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

@app.post("/upload")

async def upload_resume(file: UploadFile = File(...)):

    session_id = str(uuid.uuid4())

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as f:
        f.write(await file.read())

    docs = load_document(file_path)

    vectorstore = create_vectorstore(docs)

    retriever = vectorstore.as_retriever()

    resume_context = "\n".join(
        [doc.page_content for doc in docs]
    )

    ats_result = analyze_resume(
        resume_context
    )

    resume_context_store[session_id] = {
        "retriever": retriever,
        "resume_context": resume_context
    }

    return {
        "session_id": session_id,
        "analysis": ats_result
    }

@app.post("/chat")

async def chat(
        session_id: str = Form(...),
        message: str = Form(...)
):

    data = resume_context_store[session_id]

    response = chatbot.invoke(
        {
            "input": message,
            "resume_context": data["resume_context"]
        },
        config={
            "configurable":
            {
                "session_id": session_id
            }
        }
    )

    return JSONResponse(
        {
            "response": response.content
        }
    )