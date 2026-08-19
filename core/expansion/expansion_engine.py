from __future__ import annotations

from core.commands import (
    ParsedCommand,
    ParsedPipeline,
    Redirect,
)
from core.session import Context

from .variable_expander import VariableExpander


class ExpansionEngine:
    """
    Coordena as expansões realizadas antes da execução
    de comandos e pipelines.
    """

    def __init__(self) -> None:

        self._variable_expander = VariableExpander()

    # ==========================================================
    # COMMAND
    # ==========================================================

    def expand_command(
        self,
        command: ParsedCommand,
        context: Context,
    ) -> ParsedCommand:
        """
        Expande os argumentos de um comando.

        O comando original não é alterado.
        """

        expanded_args = [
            self._variable_expander.expand(
                argument,
                context,
            )
            for argument in command.args
        ]

        return ParsedCommand(
            info=command.info,
            args=expanded_args,
            raw=command.raw,
        )

    # ==========================================================
    # PIPELINE
    # ==========================================================

    def expand_pipeline(
        self,
        pipeline: ParsedPipeline,
        context: Context,
    ) -> ParsedPipeline:
        """
        Expande todos os comandos e o redirecionamento
        de um pipeline.

        O pipeline original não é alterado.
        """

        commands = [
            self.expand_command(
                command,
                context,
            )
            for command in pipeline.commands
        ]

        redirect = pipeline.redirect

        if redirect is not None:

            redirect = Redirect(
                operator=redirect.operator,
                target=self._variable_expander.expand(
                    redirect.target,
                    context,
                ),
            )

        return ParsedPipeline(
            commands=commands,
            redirect=redirect,
        )