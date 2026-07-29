from __future__ import annotations

import subprocess

from .builtins import BuiltinExecutor
from .commands import (
    ParsedCommand,
    ParsedPipeline,
)
from .execution_result import ExecutionResult
from .session import Context
from .utils import ExecutionError


class Executor:

    def __init__(self) -> None:

        self._builtin = BuiltinExecutor()

    def execute(
        self,
        pipeline: ParsedPipeline,
        context: Context,
    ) -> ExecutionResult:

        if len(pipeline.commands) == 1:

            result = self._builtin.execute(
                pipeline.commands[0],
                context,
            )

            if result is not None:

                context.last_exit_code = (
                    result.returncode
                )

                return result

        pipeline_command = self._build_pipeline(
            pipeline,
        )

        cmd = [
            "powershell",
            "-Command",
            pipeline_command,
        ]

        try:

            process = subprocess.run(
                cmd,
                cwd=context.cwd,
                env=context.env,
                text=True,
                capture_output=True,
                check=False,
            )

        except OSError as error:

            context.last_exit_code = -1

            raise ExecutionError(
                str(error),
            ) from error

        context.last_exit_code = (
            process.returncode
        )

        if process.returncode != 0:

            raise ExecutionError(
                process.stderr.strip()
                or "Falha ao executar o comando."
            )

        return ExecutionResult(
            stdout=process.stdout,
            stderr=process.stderr,
            returncode=process.returncode,
        )

    @classmethod
    def _build_pipeline(
        cls,
        pipeline: ParsedPipeline,
    ) -> str:

        pipeline_command = " | ".join(
            cls._build_command(command)
            for command in pipeline.commands
        )

        if pipeline.redirect is None:
            return pipeline_command

        return (
            f"{pipeline_command} "
            f"{pipeline.redirect.operator} "
            f"{pipeline.redirect.target}"
        )

    @staticmethod
    def _build_command(
        command: ParsedCommand,
    ) -> str:

        return " ".join(
            [
                command.info.powershell,
                *command.args,
            ]
        )