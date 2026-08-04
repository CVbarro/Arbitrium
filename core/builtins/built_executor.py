from __future__ import annotations

import os
from collections.abc import Callable

from ..commands import ParsedCommand
from ..commands.builtin_name import BuiltinName
from ..execution_result import ExecutionResult
from ..session import Context
from ..utils import ExecutionError
from ..variables import VariableManager
from .variable_builtin import VariableBuiltin


class BuiltinExecutor:

    def __init__(self) -> None:

        self._handlers: dict[
            str,
            Callable[
                [ParsedCommand, Context],
                ExecutionResult,
            ],
        ] = {
            BuiltinName.CD: self._cd,
            BuiltinName.PWD: self._pwd,
            BuiltinName.HISTORY: self._history,
            BuiltinName.EXPORT: self._export,
            BuiltinName.UNSET: self._unset,
            BuiltinName.VARIABLES: self._variables,
            BuiltinName.ALIAS: self._alias,
            BuiltinName.CLEAR: self._clear,
            BuiltinName.EXIT: self._exit,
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
    # Helpers
    # ---------------------------------------------------------

    @staticmethod
    def _variable_builtin(
        context: Context,
    ) -> VariableBuiltin:

        return VariableBuiltin(
            VariableManager(context)
        )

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

        builtin = BuiltinExecutor._variable_builtin(
            context,
        )

        for arg in command.args:

            if "=" not in arg:
                raise ExecutionError(
                    f"Variável inválida: {arg}"
                )

            name, value = arg.split(
                "=",
                1,
            )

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

        builtin = BuiltinExecutor._variable_builtin(
            context,
        )

        for name in command.args:
            builtin.remove(name)

        return ExecutionResult()

    @staticmethod
    def _variables(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        builtin = BuiltinExecutor._variable_builtin(
            context,
        )

        return builtin.show()

    # ---------------------------------------------------------
    # Alias
    # ---------------------------------------------------------

    @staticmethod
    def _alias(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        raise NotImplementedError(
            "Builtin 'alias' ainda não implementado."
        )

    # ---------------------------------------------------------
    # Utilidades
    # ---------------------------------------------------------

    @staticmethod
    def _clear(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        os.system(
            "cls"
            if os.name == "nt"
            else "clear"
        )

        return ExecutionResult()

    @staticmethod
    def _exit(
        command: ParsedCommand,
        context: Context,
    ) -> ExecutionResult:

        raise SystemExit