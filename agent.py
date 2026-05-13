from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.playground import Playground, serve_playground_app
from agno.storage.sqlite import SqliteStorage
from agno.tools.tavily import TavilyTools
from dotenv import load_dotenv

from reels_tools import get_transcripts, list_available_creators

load_dotenv()

copywriter = Agent(
    model=OpenAIChat(id="gpt-4.1-mini"),
    name="copywriter",
    add_history_to_messages=True,
    num_history_runs=10,
    storage=SqliteStorage(
        table_name="agent_sessions", db_file="agent_sessions.db"
    ),
    tools=[TavilyTools(), list_available_creators, get_transcripts],
    show_tool_calls=True,
    instructions=open("prompts/copywriter.md").read(),
)

playground = Playground(agents=[copywriter])
app = playground.get_app(prefix="")

if __name__ == "__main__":
    serve_playground_app("agent:app", prefix="")
