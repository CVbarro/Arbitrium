from __future__ import annotations

from dataclasses import dataclass, field

from .target import Target


@dataclass(slots=True)
class CommandTarget:
    """
    Mapeia um comando do Arbitrium para suas implementações
    nos diferentes targets suportados.
    """

    targets: dict[Target, str] = field(
        default_factory=dict,
    )

    def get(
        self,
        target: Target,
    ) -> str | None:

        return self.targets.get(target)

    def supports(
        self,
        target: Target,
    ) -> bool:

        return target in self.targets

    def add(
        self,
        target: Target,
        command: str,
    ) -> None:

        self.targets[target] = command

    def remove(
        self,
        target: Target,
    ) -> None:

        self.targets.pop(
            target,
            None,
        )

    def available_targets(
        self,
    ) -> tuple[Target, ...]:

        return tuple(self.targets.keys())