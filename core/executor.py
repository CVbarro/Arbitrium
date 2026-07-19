import subprocess

from .commands import ParsedPipeline
from .utils import ExecutionError


class Executor:

    def execute(
        self,
        pipeline: ParsedPipeline,
    ) -> subprocess.CompletedProcess[str]:
        
        powershell_command = self._build_pipeline(pipeline)

        cmd = [
            "powershell",
            "-Command",
            powershell_command,
        ]
        

        try:
            result = subprocess.run(
                cmd,
                text=True,
                capture_output=True,
                check=False,
            )

        except OSError as e:
            raise ExecutionError(str(e)) from e

        if result.returncode != 0:
            raise ExecutionError(
                result.stderr.strip()
                or "Falha ao executar o comando."
            )

        return result
    
    @staticmethod
    def _build_pipeline(pipeline: ParsedPipeline) -> str:
        commands = []

        for command in pipeline.commands:
            cmd = " ".join(
                [
                    command.info.powershell,
                    *command.args,
                ]
            )

            commands.append(cmd)

        return " | ".join(commands)

        