from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain import hub
from langchain.agents import AgentExecutor, create_structured_chat_agent
from langchain.memory import ConversationBufferMemory
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI
from wikipedia import summary
import uvicorn
from duckduckgo_search import DDGS

def duckduckgo_search(query: str) -> str:
    try:

        results = DDGS().text(query, max_results=3)
        if not results:
            return "No results found on DuckDuckGo."
        formatted_results = "\n".join(
            [f"{i+1}. {res['title']}: {res['body']}" for i, res in enumerate(results)]
        )
        return f"DuckDuckGo search results:\n{formatted_results}"
    except Exception as e:
        return f"Error during DuckDuckGo search: {str(e)}"

load_dotenv()

app = FastAPI(title="Multi Model")


def search_wikipedia(query):
    try:
        return summary(query, sentences=2)
    except Exception:
        return "I couldn't find any information on that."

llm_light = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

def wikipedia_tool_agent(input_text: str) -> str:
    return search_wikipedia(input_text)

tools = [
    Tool(
        name="DuckDuckGoSearch",
        func=duckduckgo_search,
        description="Useful for general web search queries to find quick answers or summaries."
    ),
    Tool(
        name="Wikipedia",
        func=wikipedia_tool_agent,
        description="Useful for finding information about foods or diets. Uses a lightweight model for efficiency."
    ),
]

prompt = hub.pull("hwchase17/structured-chat-agent")

llm_main = ChatOpenAI(model="gpt-4o", temperature=0)

memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

agent = create_structured_chat_agent(llm=llm_main, tools=tools, prompt=prompt)

agent_executor = AgentExecutor.from_agent_and_tools(
    agent=agent,
    tools=tools,
    verbose=True,
    memory=memory,
    handle_parsing_errors=True
)

initial_system_message = (
    "You are an intelligent and helpful information assistant. "
    "Your role is to answer user queries by searching for accurate, up-to-date, and reliable information.\n\n"
    "You have access to two tools to assist you:\n"
    "1. DuckDuckGoSearch — to retrieve the latest general web search results and summaries.\n"
    "2. Wikipedia — to get concise and factual summaries from Wikipedia articles.\n\n"
    "Use these tools effectively to provide clear, relevant, and trustworthy answers. "
    "Always strive to be precise, informative, and helpful in your responses."
)
memory.chat_memory.add_message(SystemMessage(content=initial_system_message))



class UserInput(BaseModel):
    input: str

@app.post("/chat")
async def chat_with_diet_ai(user_input: UserInput):
    memory.chat_memory.add_message(HumanMessage(content=user_input.input))
    response = agent_executor.invoke({"input": user_input.input})
    memory.chat_memory.add_message(AIMessage(content=response["output"]))
    return {"response": response["output"]}


if __name__ == "__main__":
    uvicorn.run(app, port=8080)
