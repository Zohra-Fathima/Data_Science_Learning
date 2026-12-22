from dotenv import load_dotenv
import os

load_dotenv("../08-GoogleAPI_keys/.env")

api_key = os.getenv("AGENTIC_AI_KEY")

print(api_key is not None)
# GEMINI_API_KEY

from agno.agent import Agent
from agno.models.groq import Groq

from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.scavio import ScavioTools
from agno.tools.yfinance import YFinanceTools



def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[
        # DuckDuckGoTools(),
        YFinanceTools()
        # ScavioTools(api_key=os.getenv("SCAVIO_API_KEY"))
        ],
        markdown=True,
        add_datetime_to_context=True,
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=["Format your response using markdown and use tables to display data where possible."],
        debug_mode=True
    )

gemini_agent=build_agent()

gemini_agent.print_response("Share the MSFT stock price in inr and analyst recommendations")
