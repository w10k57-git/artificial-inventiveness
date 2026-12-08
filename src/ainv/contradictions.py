import csv
import json

from .core.config import config
from .schemas.contradictions import Parameter, Principle


def load_parameters() -> list[Parameter]:
    """Load the TRIZ parameter catalog."""
    with (config.data_path / "parameters.json").open(encoding="utf-8") as file:
        return [Parameter.model_validate(record) for record in json.load(file)["parameters"]]


def load_principles() -> list[Principle]:
    """Load inventive principles with integer IDs."""
    with (config.data_path / "principles.json").open(encoding="utf-8") as file:
        return [Principle.model_validate(record) for record in json.load(file)["principles"]]


def load_matrix() -> list[list[list[int]]]:
    """Load principle IDs for each improving row and preserving column."""
    with (config.data_path / "matrix.csv").open(encoding="utf-8-sig", newline="") as file:
        return [
            [[int(value) for value in cell.split(",") if value.strip()] for cell in row]
            for row in csv.reader(file, delimiter=";")
        ]


def list_parameters() -> str:
    """List TRIZ parameter IDs, names, and descriptions as YAML."""
    return "\n".join(
        f"- id: {parameter.id}\n"
        f"  name: {json.dumps(parameter.name, ensure_ascii=False)}\n"
        f"  description: {json.dumps(parameter.description, ensure_ascii=False)}"
        for parameter in load_parameters()
    )


def list_principles() -> list[dict[str, int | str]]:
    """List inventive principle IDs and names."""
    return [{"id": principle.id, "name": principle.name} for principle in load_principles()]


def get_principle(principle_id: int) -> Principle:
    """Get an inventive principle's full record by ID."""
    for principle in load_principles():
        if principle.id == principle_id:
            return principle
    raise ValueError(f"Unknown inventive principle ID: {principle_id}")


def browse_matrix(improving_id: int, preserving_id: int | None = None) -> list[int] | dict[int, list[int]]:
    """Get principle IDs for a pair, or map preserving IDs to nonempty cells in a row."""
    matrix = load_matrix()
    if not 1 <= improving_id <= len(matrix):
        raise ValueError(f"Unknown improving parameter ID: {improving_id}")
    row = matrix[improving_id - 1]
    if preserving_id is None:
        return {parameter_id: cell for parameter_id, cell in enumerate(row, start=1) if cell}
    if not 1 <= preserving_id <= len(row):
        raise ValueError(f"Unknown preserving parameter ID: {preserving_id}")
    return row[preserving_id - 1]
