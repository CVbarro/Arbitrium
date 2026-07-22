from dataclasses import dataclass


@dataclass(slots=True)
class ExecutionResult:
    stdout: str = ""
    stderr: str = ""
    returncode: int = 0