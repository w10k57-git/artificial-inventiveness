import logging
from pathlib import Path
from random import randint

from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider

from ainv.core.config import config
from ainv.core.logging import setup_logging

log = logging.getLogger(__name__)


def main() -> None:
    setup_logging()
    model = OllamaModel(
        config.OLLAMA_MODEL,
        provider=OllamaProvider(
            base_url=config.OLLAMA_BASE_URL,
            api_key=config.OLLAMA_API_KEY,
        ),
    )

    agent = Agent(model, instructions="Use the roll_die tool when asked to roll a die.")

    @agent.tool_plain
    def roll_die(sides: int) -> int:
        """Roll a die with the given number of sides and return the result."""
        log.info("Tool call: roll_die %s", {"sides": sides})
        return randint(1, sides)

    # Alternative to the agent and decorated tool above:
    # def roll_die(sides: int) -> int:
    #     """Roll a die with the given number of sides and return the result."""
    #     log.info("Tool call: roll_die %s", {"sides": sides})
    #     return randint(1, sides)
    #
    # agent = Agent(
    #     model,
    #     instructions="Use the roll_die tool when asked to roll a die.",
    #     tools=[roll_die],
    # )

    result = agent.run_sync("Roll a six-sided die and tell me the result.")
    transcript = result.new_messages_json()
    Path(__file__).with_name("messages.json").write_bytes(transcript)

    log.info("Answer: %s", result.output)


if __name__ == "__main__":
    main()
