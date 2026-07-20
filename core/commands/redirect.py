from dataclasses import dataclass


@dataclass(frozen=True)
class Redirect:

    operator: str
    target: str