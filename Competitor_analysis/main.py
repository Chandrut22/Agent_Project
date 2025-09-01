import streamlit as st
from praisonaiagents import Agent
from praisonaiagents.tools import duckduckgo

# Initialize the agent
competitive_agent = Agent(
    name="CompetitiveAnalystGPT",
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

# Streamlit app
st.title("Competitive Analysis GPT")
st.write("Welcome to Competitive Analysis GPT! Please provide the following details to generate a competitive analysis.")

# Input fields for user details
startup_name = st.text_input("Startup Name", placeholder="Enter the name of the startup")
industry = st.text_input("Industry/Domain", placeholder="e.g., Fintech, SaaS, AI")
description = st.text_area("Brief Description", placeholder="Provide a brief description of the startup's product or service")
competitors = st.text_area("Key Competitors (if known)", placeholder="List any known competitors")
website = st.text_input("Website (optional)", placeholder="Enter the startup's website URL")

# Button to generate analysis
if st.button("Generate Analysis"):
    if not startup_name or not industry or not description:
        st.error("Please fill in the required fields: Startup Name, Industry/Domain, and Brief Description.")
    else:
        # Combine user inputs into a query for the agent
        user_query = f"""
        Startup Name: {startup_name}
        Industry/Domain: {industry}
        Brief Description: {description}
        Key Competitors: {competitors if competitors else 'Not provided'}
        Website: {website if website else 'Not provided'}
        """
        
        # Get the response from the agent
        with st.spinner("Generating competitive analysis..."):
            response = competitive_agent.start(user_query)
        
        # Display the response
        st.markdown("### Competitive Analysis")
        st.markdown(response)

st.write("Type 'exit' in the input fields to stop the application.")