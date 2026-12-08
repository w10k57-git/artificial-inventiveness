from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.models.openrouter import OpenRouterModel
from pydantic_ai.providers.openrouter import OpenRouterProvider

from ainv.core.config import config


class Meeting(BaseModel):
    title: str
    day: str
    time: str


def main() -> None:
    if not config.OPENROUTER_API_KEY:
        raise SystemExit("Set OPENROUTER_API_KEY in .env to run this example.")

    model = OpenRouterModel(
        config.OPENROUTER_MODEL,
        provider=OpenRouterProvider(api_key=config.OPENROUTER_API_KEY),
    )
    agent = Agent(
        model,
        output_type=Meeting,
        instructions="Extract the meeting details from the given text.",
    )
    result = agent.run_sync("The project kickoff is on Tuesday at 10:00.")
    print(result.output.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
