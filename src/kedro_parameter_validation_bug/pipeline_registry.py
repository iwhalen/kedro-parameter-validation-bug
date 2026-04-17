"""Project pipelines."""

from __future__ import annotations

from kedro.pipeline import Pipeline, Node
from pydantic import BaseModel


class ConfigSchema(BaseModel):
    key_1: str
    key_2: int


def echo(config: ConfigSchema):
    print(config.key_1)


def base_pipeline() -> Pipeline:
    return Pipeline([Node(echo, "params:config", None)])


def register_pipelines() -> dict[str, Pipeline]:
    return {"__default__": Pipeline(base_pipeline(), namespace="bug")}
