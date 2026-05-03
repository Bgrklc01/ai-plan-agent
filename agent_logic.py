import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

def plan_tasks(user_input):
    api_key = os.getenv("OPENAI_API_KEY")
    llm = ChatOpenAI(model="gpt-4o-mini", api_key=api_key)

    template = """
    Sen bir zaman yönetimi uzmanısın. Kullanıcının verdiği şu görevleri:
    1. Önem sırasına göre sırala.
    2. Her biri için tahmini süre belirle.
    3. Mantıklı bir günlük akış şablonu oluştur.

    Görevler: {tasks}
    """
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | llm

    response = chain.invoke({"tasks": user_input})
    return response.content