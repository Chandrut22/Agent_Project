from praisonaiagents import Agent
from praisonaiagents.tools import duckduckgo

seo_optimizer_agent = Agent(
    name="SEOOptimizerGPT",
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

print("Welcome to SEO Optimization GPT")
print("Please provide the following details for optimization:\n")
response = seo_optimizer_agent.start("Ask the question")
print(response)

while(True):
    user = input("User: ")
    if user.lower() == "exit":
        break
    response = seo_optimizer_agent.start(user)
    print(response)