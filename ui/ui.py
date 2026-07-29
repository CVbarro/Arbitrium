from collections import defaultdict
from difflib import get_close_matches

from rich import box
from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from core.commands import CommandInfo

from .prompt_session import PromptSession


class UI:

    VERSION = "0.7.0"

    BANNER = r"""
        █████╗ ██████╗ ██████╗ ██╗████████╗██████╗ ██╗██╗   ██╗███╗   ███╗
       ██╔══██╗██╔══██╗██╔══██╗██║╚══██╔══╝██╔══██╗██║██║   ██║████╗ ████║
       ███████║██████╔╝██████╔╝██║   ██║   ██████╔╝██║██║   ██║██╔████╔██║
       ██╔══██║██╔══██╗██╔══██╗██║   ██║   ██╔══██╗██║██║   ██║██║╚██╔╝██║
       ██║  ██║██║  ██║██████╔╝██║   ██║   ██║  ██║██║╚██████╔╝██║ ╚═╝ ██║
       ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝ ╚═════╝ ╚═╝     ╚═╝
"""

    _console = Console()

    _prompt: PromptSession | None = None

    # ==========================================================
    # INPUT
    # ==========================================================

    @classmethod
    def configure_prompt(
        cls,
        prompt: PromptSession,
    ) -> None:

        cls._prompt = prompt

    @classmethod
    def prompt(cls) -> str:

        if cls._prompt is None:
            raise RuntimeError(
                "PromptSession não configurado."
            )

        return cls._prompt.prompt()

    # ==========================================================
    # OUTPUT
    # ==========================================================

    @classmethod
    def output(cls, message: str) -> None:
        cls._console.print(message)

    @classmethod
    def info(cls, message: str) -> None:
        cls._console.print(f"[cyan]ℹ {message}[/cyan]")

    @classmethod
    def success(cls, message: str) -> None:
        cls._console.print(f"[green]✔ {message}[/green]")

    @classmethod
    def warning(cls, message: str) -> None:
        cls._console.print(f"[yellow]⚠ {message}[/yellow]")

    @classmethod
    def error(cls, message: str) -> None:
        cls._console.print(f"[red]✖ {message}[/red]")

    # ==========================================================
    # BRANDING
    # ==========================================================

    @classmethod
    def banner(cls) -> None:

        cls._console.print(

            Align.center(

                Panel.fit(

                    f"[bold #F5F5F5]{cls.BANNER}[/bold #F5F5F5]",

                    title="[bold #B08D57]ARBITRIUM[/bold #B08D57]",

                    subtitle=f"[italic #8C8C8C]v{cls.VERSION}[/italic #8C8C8C]",

                    border_style="#4A4A4A",

                    box=box.DOUBLE,

                    padding=(0, 3),

                )

            )

        )

    # ==========================================================
    # HELP
    # ==========================================================

    @classmethod
    def help(cls, commands: dict[str, CommandInfo]) -> None:

        categories: dict[str, list[tuple[str, CommandInfo]]] = defaultdict(list)

        for command, info in commands.items():
            categories[info.category].append((command, info))

        cls._console.print()

        for category in sorted(categories):

            table = Table(
                title=f"[bold #B08D57]{category}[/bold #B08D57]",
                border_style="#4A4A4A",
                header_style="bold white",
                box=box.ROUNDED,
            )

            table.add_column(
                "Comando",
                style="#B08D57",
                no_wrap=True,
            )

            table.add_column(
                "Descrição",
                style="white",
            )

            for command, info in sorted(categories[category]):
                table.add_row(command, info.description)

            cls._console.print(table)

        table = Table(
            title="[bold #B08D57]Sistema[/bold #B08D57]",
            border_style="#4A4A4A",
            header_style="bold white",
            box=box.ROUNDED,
        )

        table.add_column(
            "Comando",
            style="#B08D57",
            no_wrap=True,
        )

        table.add_column(
            "Descrição",
            style="white",
        )

        table.add_row("ajuda", "Mostra esta ajuda")
        table.add_row("sair", "Encerra o Arbitrium")

        cls._console.print(table)

    @classmethod
    def command_not_found(
        cls,
        command: str,
        commands: dict[str, CommandInfo],
    ) -> None:

        cls.error(f"Comando desconhecido: '{command}'")

        suggestions = get_close_matches(
            command,
            commands.keys(),
            n=3,
            cutoff=0.6,
        )

        if suggestions:

            cls._console.print()

            cls._console.print(
                "[bold #B08D57]Você quis dizer?[/bold #B08D57]"
            )

            for suggestion in suggestions:
                cls._console.print(
                    f"  • [bold]{suggestion}[/bold]"
                )

    # ==========================================================
    # SESSION
    # ==========================================================

    @classmethod
    def exit(cls) -> None:
        cls._console.print(
            "[yellow]Encerrando Arbitrium...[/yellow]"
        )