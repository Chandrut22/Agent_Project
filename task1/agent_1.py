from fastapi import FastAPI, Query
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_openai import ChatOpenAI
import uvicorn

load_dotenv()

app = FastAPI()
model = ChatOpenAI(model="gpt-4o")

@app.get("/joke")
async def joke(topic: str = Query(..., description="Topic for the joke")):
    if not topic:
        topic = "general"
    template = "Tell me a joke about {topic}."
    prompt_template = ChatPromptTemplate.from_template(template)
    prompt = prompt_template.invoke({"topic": topic})
    result = model.invoke(prompt)
    return {"joke": result.content}

@app.get("/multi-jokes")
async def multi_jokes(topic: str = Query(None, description="Topic for jokes"), joke_count: int = Query(3, description="Number of jokes to tell")):
    if not topic:
        topic = "general"
    messages = [
        SystemMessagePromptTemplate.from_template("You are a comedian who tells jokes about {topic}."),
        HumanMessagePromptTemplate.from_template("Tell me {joke_count} jokes."),
    ]
    prompt_template = ChatPromptTemplate.from_messages(messages)
    prompt = prompt_template.invoke({"topic": topic, "joke_count": joke_count})
    result = model.invoke(prompt)
    return {"jokes": result.content}

if __name__ == "__main__":
    uvicorn.run(app, port=8000)
