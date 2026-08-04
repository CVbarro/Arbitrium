import os
from dataclasses import dataclass, field
from pathlib import Path

from ..commands import Target


@dataclass(slots=True)
class Context:

    cwd: Path = field(default_factory=Path.cwd)

    env: dict[str, str] = field(
        default_factory=lambda: dict(os.environ)
    )

    history: list[str] = field(
        default_factory=list
    )

    last_exit_code: int = 0

    target: Target = Target.POWERSHELL

    # ---------------------------------------------------------
    # Histórico
    # ---------------------------------------------------------

    def record(
        self,
        raw_command: str,
    ) -> None:

        self.history.append(raw_command)

    # ---------------------------------------------------------
    # Navegação
    # ---------------------------------------------------------

    def change_dir(
        self,
        path: str | Path,
    ) -> None:

        path = Path(path)

        if not path.is_absolute():
            path = self.cwd / path

        new_path = path.resolve()

        if not new_path.is_dir():
            raise NotADirectoryError(
                f"Diretório não encontrado: {new_path}"
            )

        self.cwd = new_path

    # ---------------------------------------------------------
    # Runtime
    # ---------------------------------------------------------

    def change_target(
        self,
        target: Target,
    ) -> None:

        self.target = target