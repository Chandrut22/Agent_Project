from dotenv import load_dotenv
from langchain import hub
from langchain.agents import AgentExecutor, create_structured_chat_agent
from langchain.memory import ConversationBufferMemory
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI

load_dotenv()

# 🛠️ TOOL 1: Calorie estimator
def get_calories(food):
    food = food.lower()
    calories_db = {
        "apple": 95,
        "banana": 105,
        "rice": 206,
        "chicken breast": 165,
        "broccoli": 55,
        "egg": 78,
        "salad": 150,
        "paneer": 265,
    }
    return f"{food.title()} contains approximately {calories_db.get(food, 'an unknown number of')} calories."

# 🛠️ TOOL 2: Wikipedia search for food/diet info
def search_wikipedia(query):
    from wikipedia import summary
    try:
        return summary(query, sentences=2)
    except:
        return "I couldn't find any information on that."

tools = [
    Tool(
        name="CalorieEstimator",
        func=get_calories,
        description="Gives an approximate calorie count for a given food item."
    ),
    Tool(
        name="Wikipedia",
        func=search_wikipedia,
        description="Useful for finding information about foods or diets."
    ),
]

# 🤖 Pull structured chat prompt
prompt = hub.pull("hwchase17/structured-chat-agent")

llm = ChatOpenAI(model="gpt-4o")

# 🧠 Memory to track conversation
memory = ConversationBufferMemory(
    memory_key="chat_history", return_messages=True
)

# 🔧 Create the diet planner agent
agent = create_structured_chat_agent(llm=llm, tools=tools, prompt=prompt)

agent_executor = AgentExecutor.from_agent_and_tools(
    agent=agent,
    tools=tools,
    verbose=True,
    memory=memory,
    handle_parsing_errors=True,
)

# 🧾 System prompt for diet planner role
initial_message = (
    "You are a helpful Diet Planner AI. You help users plan healthy meals, "
    "estimate calories, and suggest nutritious foods. Use available tools like CalorieEstimator and Wikipedia if needed."
)
memory.chat_memory.add_message(SystemMessage(content=initial_message))

# 💬 Conversation loop
if __name__ == "__main__":
    while True:
        user_input = input("User: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        memory.chat_memory.add_message(HumanMessage(content=user_input))

        response = agent_executor.invoke({"input": user_input})
        print("Bot:", response["output"])

        memory.chat_memory.add_message(AIMessage(content=response["output"]))
