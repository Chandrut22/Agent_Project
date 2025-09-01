import streamlit as st
from praisonaiagents import Agent
from praisonaiagents.tools import duckduckgo

if "messages" not in st.session_state:
    st.session_state.messages = []
    initial_message = (
        "👋 Hi! I'm CompetitiveAnalysisAgent. I can help you analyze any tech startup.\n\n"
        "To get started, please provide the **name of the startup** you want me to research. "
        "I'll ask a few more questions to understand it better and then generate a full competitive analysis."
    )
    st.session_state.messages.append({"role": "assistant", "content": initial_message})

competitive_agent = Agent(
    name="CompetitiveAnalystAgent",
    role="Startup Analyst",
    goal="Generate detailed competitive analysis for tech startups",
    instructions="""
    You are a Competitive Analysis Agent.

    Given a tech startup name (and optional context like its domain or industry), return a structured markdown analysis with the following sections:

    - Company Name
    - Use Cases
    - Target Customer Profile
    - Key Features
    - Popular Integrations
    - Investor Names
    - Investor Leads
    - Founded Date

    Use the DuckDuckGo tool if needed to improve your research.
    Ask the user for more details if needed, and ask 5 questions to get the best results. After that, provide the analysis.
    Identify the competitors of the startup and provide a competitor analysis.
    Keep responses clean and markdown-friendly.
    """,
    tools=[duckduckgo],
    llm="gemini/gemini-2.0-flash",
)

st.set_page_config(page_title="Competitive Analysis Agent", layout="wide")
st.title("Competitive Analysis Agent")
st.caption("Chat with a Startup Analyst AI to get deep insights into any tech startup.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about a startup to begin competitive analysis..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing the startup..."):
            try:
                response = competitive_agent.start(prompt)
            except Exception as e:
                response = f"Error: {str(e)}"
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
