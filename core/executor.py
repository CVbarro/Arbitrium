import subprocess
from .commands import ParsedCommand


class Executor():
    
    def execute(self, command: ParsedCommand) -> subprocess.CompletedProcess[str]:
        cmd = [
            "powershell",
            "-Command",
            command.command.powershell,
            *command.args,
        ]

        return subprocess.run(
            cmd,
            text= True,
            capture_output= True
        )