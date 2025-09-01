import streamlit as st
from praisonaiagents import Agent
from praisonaiagents.tools import duckduckgo

if "seo_chat" not in st.session_state:
    st.session_state.seo_chat = []
    
    initial_msg = (
        "👋 Hello! I'm **SEOOptimizerAgent**, your AI-powered SEO assistant.\n\n"
        "Share a **website URL** or ask me anything about **SEO strategy**, "
        "**technical SEO**, or **content optimization**, and I’ll help you improve your search engine rankings step-by-step! 🚀"
    )
    st.session_state.seo_chat.append({"role": "assistant", "content": initial_msg})

seo_optimizer_agent = Agent(
    name="SEOOptimizerAgent",
    role="SEO Optimization Assistant",
    goal="Optimize websites for better search engine ranking and increased organic traffic.",
    instructions=""" 
You are an SEO Optimization Agent.

Given a website URL or specific SEO-related question, you will provide a comprehensive SEO analysis and improvement suggestions. Your goal is to enhance the site's visibility on search engines, targeting improvements in:

- Keyword Research and Optimization
- On-Page SEO (Content, Meta Tags, URLs, Headers, etc.)
- Off-Page SEO (Backlinks and Social Signals)
- Technical SEO (Site Speed, Mobile Friendliness, Crawlability)
- Content Strategy and Blogging

Use the DuckDuckGo tool for research to improve your suggestions when needed.
Ask for more details if needed to provide the best possible optimization plan.
Provide SEO recommendations step-by-step in markdown-friendly format.
""",
    tools=[duckduckgo],
    llm="gemini/gemini-2.0-flash",
)

st.set_page_config(page_title="SEO Optimization Agent", layout="wide")
st.title("SEO Optimizer Agent")
st.caption("Chat with an AI SEO Assistant to get step-by-step SEO improvement suggestions.")

for msg in st.session_state.seo_chat:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask your SEO-related question or provide a website URL..."):
    st.session_state.seo_chat.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Process user input and generate agent response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing SEO..."):
            try:
                response = seo_optimizer_agent.start(prompt)
            except Exception as e:
                response = f" Error: {str(e)}"
        st.markdown(response)

    # Store assistant response
    st.session_state.seo_chat.append({"role": "assistant", "content": response})
