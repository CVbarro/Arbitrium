from __future__ import annotations

from abc import ABC, abstractmethod


class Runtime(ABC):

    @property
    @abstractmethod
    def launcher(self) -> list[str]:
        ...

    @property
    @abstractmethod
    def name(self) -> str:
        ...

    def build_command(
        self,
        command: str,
    ) -> list[str]:
        """
        Constrói o comando completo que será enviado ao subprocess.
        """

        return [
            *self.launcher,
            command,
        ]