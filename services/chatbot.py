from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables.history import RunnableWithMessageHistory

from utils.session_history import get_session_history

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are an AI Resume Coach.

            Help user improve resume,
            skills,
            projects,
            ATS score,
            interview preparation.

            Use uploaded resume context.

            Resume:

            {resume_context}
            """
        ),
        ("human", "{input}")
    ]
)

chain = prompt | llm

chatbot = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input"
)