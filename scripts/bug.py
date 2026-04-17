# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "kedro==1.3.1",
#     "pydantic>=2",
# ]
# ///

from __future__ import annotations

from typing import Any

from kedro.pipeline import Pipeline, node
from kedro.validation.parameter_validator import ParameterValidator
from pydantic import BaseModel


class DemoConfig(BaseModel):
    my_name: str
    options: dict[str, Any]


def expects_typed_config(config: DemoConfig) -> str:
    return config.my_name


def main() -> None:
    inner = Pipeline([node(expects_typed_config, ["params:config"], "unused")])

    wrapped = Pipeline(
        inner,
        namespace="demo",
    )

    raw_params = {
        "demo.config": {
            "my_name": "dummy",
            "options": {},
        }
    }

    validator = ParameterValidator({"demo_pipeline": wrapped})
    requirements = validator.type_extractor.extract_types_from_pipelines()
    validated = validator.validate_raw_params(raw_params)
    value = validated["demo.config"]

    print("extracted requirements:", requirements)
    print("Kedro validated type:", type(value).__name__)
    print(
        "manual model_validate() type:",
        type(DemoConfig.model_validate(raw_params["demo.config"])).__name__,
    )

    expects_typed_config(value)


if __name__ == "__main__":
    main()
