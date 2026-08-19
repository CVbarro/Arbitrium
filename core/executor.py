from __future__ import annotations

import subprocess

from .builtins import BuiltinExecutor
from .commands import (
    ParsedCommand,
    ParsedPipeline,
    Target,
)
from .execution_result import ExecutionResult
from .expansion import ExpansionEngine
from .runtime import RuntimeFactory
from .session import Context
from .utils import ExecutionError


class Executor:

    def __init__(self) -> None:

        self._builtin = BuiltinExecutor()
        self._runtime = RuntimeFactory()
        self._expansion = ExpansionEngine()

    def execute(
        self,
        pipeline: ParsedPipeline,
        context: Context,
    ) -> ExecutionResult:

        # =====================================================
        # EXPANSION
        # =====================================================

        pipeline = self._expansion.expand_pipeline(
            pipeline,
            context,
        )

        # =====================================================
        # BUILTIN
        # =====================================================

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

        # =====================================================
        # RUNTIME
        # =====================================================

        runtime = self._runtime.get(
            context.target,
        )

        pipeline_command = self._build_pipeline(
            pipeline,
            context.target,
        )

        cmd = runtime.build_command(
            pipeline_command,
        )

        # =====================================================
        # EXECUTION
        # =====================================================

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

        # =====================================================
        # RESULT
        # =====================================================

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
        target: Target,
    ) -> str:

        pipeline_command = " | ".join(
            cls._build_command(
                command,
                target,
            )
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
        target: Target,
    ) -> str:

        if command.info.command is None:

            raise ExecutionError(
                f"O comando '{command.info.name}' "
                f"não possui implementação."
            )

        executable = command.info.command.get(
            target,
        )

        if executable is None:

            raise ExecutionError(
                f"O comando '{command.info.name}' "
                f"não possui implementação para "
                f"{target.value}."
            )

        return " ".join(
            [
                executable,
                *command.args,
            ]
        )