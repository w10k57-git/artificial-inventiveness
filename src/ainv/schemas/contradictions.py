from pydantic import BaseModel, Field


class Parameter(BaseModel):
    id: int
    name: str
    description: str = ""
    examples: list[str] = Field(default_factory=list)


class Principle(BaseModel):
    id: int
    name: str
    description: str = ""
    rules: list[str] = Field(default_factory=list)
    hints: list[str] = Field(default_factory=list)
    examples: list[str] = Field(default_factory=list)
    comment: str = ""


class ConflictingPair(BaseModel):
    improving_ids: list[int] = Field(description="The list of typical TRIZ parameters that are to be improved")
    preserving_ids: list[int] = Field(description="The list of typical TRIZ parameters that are to be preserved")
