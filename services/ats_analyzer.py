from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

from services.prompts import ATS_PROMPT

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

prompt = PromptTemplate(
    template=ATS_PROMPT,
    input_variables=["resume"]
)

chain = prompt | llm

def analyze_resume(resume_text):

    response = chain.invoke({
        "resume": resume_text
    })

    return response.content