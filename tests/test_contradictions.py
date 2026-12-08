import json

from ainv.contradictions import (
    browse_matrix,
    get_principle,
    list_parameters,
    list_principles,
    load_matrix,
    load_parameters,
    load_principles,
)
from ainv.core.config import config


def test_parameter_catalog() -> None:
    source = json.loads((config.data_path / "parameters.json").read_text(encoding="utf-8"))
    assert [parameter.model_dump() for parameter in load_parameters()] == source["parameters"]

    first = source["parameters"][0]
    lines = list_parameters().splitlines()
    assert lines[:3] == [
        f"- id: {first['id']}",
        f"  name: {json.dumps(first['name'], ensure_ascii=False)}",
        f"  description: {json.dumps(first['description'], ensure_ascii=False)}",
    ]
    assert sum(line.startswith("- id: ") for line in lines) == len(source["parameters"])


def test_principle_catalog() -> None:
    source = json.loads((config.data_path / "principles.json").read_text(encoding="utf-8"))
    expected = [dict(record, id=int(record["id"])) for record in source["principles"]]
    assert [principle.model_dump() for principle in load_principles()] == expected
    assert list_principles() == [{"id": record["id"], "name": record["name"]} for record in expected]
    assert get_principle(1).model_dump() == expected[0]


def test_load_matrix() -> None:
    matrix = load_matrix()
    assert len(matrix) == 39
    assert all(len(row) == 39 for row in matrix)
    assert matrix[0][37] == [26, 35, 18, 19]
    assert matrix[7][24] == [35, 16, 32, 18]


def test_browse_matrix() -> None:
    assert browse_matrix(14, 2) == [40, 26, 27, 1]
    assert browse_matrix(2, 14) == [28, 2, 10, 27]
    assert browse_matrix(14, 14) == []

    row = browse_matrix(14)
    assert isinstance(row, dict)
    assert row[2] == [40, 26, 27, 1]
    assert 14 not in row
