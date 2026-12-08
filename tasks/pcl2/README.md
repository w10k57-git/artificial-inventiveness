# PCL2 — Extract conflicting parameters

For each `description` in [extraction_task.json](extraction_task.json), use
structured output to identify the TRIZ parameter candidates on both sides
of the trade-off.

Start with the [Ollama example](../../examples/extraction/extraction_ollama.py)
or the [OpenRouter example](../../examples/extraction/extraction_or.py). Both
show how to use a Pydantic schema as the agent's `output_type`.
