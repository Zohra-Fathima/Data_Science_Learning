from dotenv import load_dotenv
import os

load_dotenv("../08-GoogleAPI_keys/.env")

api_key = os.getenv("AGENTIC_AI_KEY")

print(api_key is not None)

from agno.agent import Agent
from agno.models.groq import Groq
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

db=SqliteDb(db_file="agno.db")
db.clear_memories()


def build_agent():
    return Agent(
        db=db,
        model=Groq(id="openai/gpt-oss-120b"),
        markdown=True,
        add_history_to_context=True,
        update_memory_on_run=True
    )

agent=build_agent()

user_id="zohra@gmail.com"

agent.print_response("my name is zohra and i am currently pursuing my bca degree",user_id=user_id)
agent.print_response("who am i?",user_id=user_id)

memories=agent.get_user_memories(
    user_id=user_id
)

print("memories: ")
print(memories)