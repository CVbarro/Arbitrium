from __future__ import annotations

from core.commands import Target

from .bash_runtime import BashRuntime
from .cmd_runtime import CmdRuntime
from .powershell_runtime import PowerShellRuntime
from .runtime import Runtime


class RuntimeFactory:

    _RUNTIMES: dict[Target, Runtime] = {
        Target.POWERSHELL: PowerShellRuntime(),
        Target.BASH: BashRuntime(),
        Target.CMD: CmdRuntime(),
    }

    @classmethod
    def get(
        cls,
        target: Target,
    ) -> Runtime:

        runtime = cls._RUNTIMES.get(target)

        if runtime is None:
            raise ValueError(
                f"Runtime '{target.value}' não suportado."
            )

        return runtime