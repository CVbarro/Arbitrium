import subprocess

from .commands import ParsedCommand, ParsedPipeline
from .session import Context
from .utils import ExecutionError


class Executor:

    def execute(
        self,
        pipeline: ParsedPipeline,
        context: Context,
    ) -> subprocess.CompletedProcess[str]:

        pipeline_command = self._build_pipeline(pipeline)

        cmd = [
            "powershell",
            "-Command",
            pipeline_command,
        ]

        try:
            result = subprocess.run(
                cmd,
                cwd=context.cwd,
                env=context.env,
                text=True,
                capture_output=True,
                check=False,
            )

        except OSError as e:
            context.last_exit_code = -1
            raise ExecutionError(str(e)) from e

        context.last_exit_code = result.returncode

        if result.returncode != 0:
            raise ExecutionError(
                result.stderr.strip()
                or "Falha ao executar o comando."
            )

        return result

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