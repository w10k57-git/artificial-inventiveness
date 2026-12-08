from dotenv import load_dotenv
from pydantic_ai import Agent

from ainv.core.config import config

load_dotenv()

agent = Agent(
    f"ollama:{config.OLLAMA_MODEL}",
    instructions="Be concise, reply with one sentence.",
)

result = agent.run_sync('Where does "hello world" come from?')
print(result.output)
