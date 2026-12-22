from dotenv import load_dotenv
import os

load_dotenv("../08-GoogleAPI_keys/.env")

api_key = os.getenv("AGENTIC_AI_KEY")

print(api_key is not None)
# GEMINI_API_KEY

from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team


eng_agent=Agent(name="English Agent", role="You answer questions in English")
chi_agent=Agent(name="Chinese Agent", role="You answer questions in Chinese")
hindi_agent=Agent(name="hindi Agent", role="You answer questions in English")

team_leader=Team(
    name="answer and translation team",
    members=[eng_agent,chi_agent,hindi_agent],
    model=Groq(id="openai/gpt-oss-120b"),
    markdown=True,
    show_members_responses=True,
    instructions="all member agents must respond to answer the query in their specific language. do not route to just one agent. ouput the response of all agents (hindi, english and chinese)"
)

team_leader.print_response("what is the capital of india?")
