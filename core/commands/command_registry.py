from .command_info import CommandInfo
from .file_content_commands import FILE_CONTENT
from .filesystem_commands import FILESYSTEM
from .formatting_commands import FORMATTING
from .modules_commands import MODULES
from .network_commands import NETWORK
from .object_commands import OBJECTS
from .process_commands import PROCESS
from .shell_commands import SHELL
from .system_commands import SYSTEM
from .variable_commands import VARIABLES


class CommandRegistry:

    COMMANDS: dict[str, CommandInfo] = {
        **FILESYSTEM,
        **FILE_CONTENT,
        **PROCESS,
        **OBJECTS,
        **VARIABLES,
        **NETWORK,
        **MODULES,
        **FORMATTING,
        **SYSTEM,
        **SHELL,
    }

    @classmethod
    def get(
        cls,
        name: str,
    ) -> CommandInfo | None:
        return cls.COMMANDS.get(name)

    @classmethod
    def exists(
        cls,
        name: str,
    ) -> bool:
        return name in cls.COMMANDS

    @classmethod
    def all(
        cls,
    ) -> dict[str, CommandInfo]:
        return cls.COMMANDS.copy()