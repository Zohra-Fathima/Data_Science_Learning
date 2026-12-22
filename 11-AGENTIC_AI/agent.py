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


def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[
        DuckDuckGoTools(),
        # ScavioTools(api_key=os.getenv("SCAVIO_API_KEY"))
        ],
        markdown=True,
        add_datetime_to_context=True,
        instructions="you are a helpful and expert travel agent"
    )

gemini_agent=build_agent()

gemini_agent.print_response("suggest me the most recent video uploaded by apna college in their youtube account?")
