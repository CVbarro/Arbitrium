from __future__ import annotations

from core.execution_result import ExecutionResult
from core.utils import ExecutionError
from core.variables import VariableManager


class VariableBuiltin:

    def __init__(
        self,
        manager: VariableManager,
    ) -> None:

        self._manager = manager

    def set(
        self,
        name: str,
        value: str,
    ) -> ExecutionResult:

        self._manager.set(
            name,
            value,
        )

        return ExecutionResult(
            stdout=f"{name}={value}\n",
            stderr="",
            returncode=0,
        )

    def remove(
        self,
        name: str,
    ) -> ExecutionResult:

        if not self._manager.remove(name):

            raise ExecutionError(
                f"Variável '{name}' não encontrada."
            )

        return ExecutionResult(
            stdout=f"Variável '{name}' removida.\n",
            stderr="",
            returncode=0,
        )

    def show(
        self,
    ) -> ExecutionResult:

        variables = self._manager.all()

        if not variables:

            return ExecutionResult(
                stdout="Nenhuma variável definida.\n",
                stderr="",
                returncode=0,
            )

        lines = [
            f"{name}={value}"
            for name, value in sorted(
                variables.items()
            )
        ]

        return ExecutionResult(
            stdout="\n".join(lines) + "\n",
            stderr="",
            returncode=0,
        )