import subprocess

from .commands import ParsedCommand
from .utils import ExecutionError


class Executor:
    
    def execute(self, command: ParsedCommand) -> subprocess.CompletedProcess[str]:
        cmd = [
            "powershell",
            "-Command",
            command.info.powershell,
            *command.args,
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
                result.stderr.strip() or "Falha ao executar o comando."
            )
        
        return result