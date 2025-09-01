from praisonaiagents import Agent

agent = Agent(
    name="Knowledge Agent",
    instructions="You answer questions based on the provided knowledge.",
    knowledge=["Chandru_Resume.pdf"],
    llm="gemini/gemini-2.0-flash"
)

agent.start("What is KAG in one line?")
