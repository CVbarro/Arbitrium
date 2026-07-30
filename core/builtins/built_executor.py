from __future__ import annotations

import os

from ..commands import ParsedCommand
from ..execution_result import ExecutionResult
from ..session import Context
from ..utils import ExecutionError
from ..variables import VariableManager
from .variable_builtin import VariableBuiltin


class BuiltinExecutor:

    def __init__(self) -> None:

        self._handlers = {
            "cd": self._cd,
            "pwd": self._pwd,
            "history": self._history,
            "export": self._export,
            "unset": self._unset,
            "alias": self._alias,
            "clear": self._clear,
            "exit": self._exit,
            "variables": self._variables,
        }

    def execute(
        self,
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult | None:

        builtin = command.info.builtin

        if builtin is None:
            return None

        handler = self._handlers.get(builtin)

        if handler is None:
            raise ExecutionError(
                f"Builtin '{builtin}' não implementado."
            )

        return handler(command, context)

    # ---------------------------------------------------------
    # Navegação
    # ---------------------------------------------------------

    @staticmethod
    def _cd(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        context.change_dir(command.args[0])

        return ExecutionResult()

    @staticmethod
    def _pwd(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        return ExecutionResult(
            stdout=str(context.cwd),
        )

    # ---------------------------------------------------------
    # Histórico
    # ---------------------------------------------------------

    @staticmethod
    def _history(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        history = "\n".join(
            f"{i:>4}  {cmd}"
            for i, cmd in enumerate(
                context.history,
                start=1,
            )
        )

        return ExecutionResult(
            stdout=history,
        )

    # ---------------------------------------------------------
    # Variáveis
    # ---------------------------------------------------------

    @staticmethod
    def _export(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        builtin = VariableBuiltin(
            VariableManager(context)
        )

        for arg in command.args:

            if "=" not in arg:
                raise ExecutionError(
                    f"Variável inválida: {arg}"
                )

            name, value = arg.split("=", 1)

            builtin.set(
                name,
                value,
            )

        return ExecutionResult()

    @staticmethod
    def _unset(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        builtin = VariableBuiltin(
            VariableManager(context)
        )

        for name in command.args:
            builtin.remove(name)

        return ExecutionResult()

    @staticmethod
    def _alias(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        raise NotImplementedError(
            "Builtin 'alias' ainda não implementado."
        )

    @staticmethod
    def _variables(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        builtin = VariableBuiltin(
            VariableManager(context)
        )

        return builtin.show()

    # ---------------------------------------------------------
    # Utilidades
    # ---------------------------------------------------------

    @staticmethod
    def _clear(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        os.system("cls")

        return ExecutionResult()

    @staticmethod
    def _exit(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        raise SystemExit