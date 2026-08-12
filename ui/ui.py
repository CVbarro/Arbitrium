from __future__ import annotations

from difflib import get_close_matches

from rich import box
from rich.align import Align
from rich.console import Console
from rich.panel import Panel

from core.commands import CommandInfo
from core.help import HelpRenderer, HelpSystem

from .prompt_session import PromptSession


class UI:

    VERSION = "0.9.0"

    BANNER = r"""
    █████╗ ██████╗ ██████╗ ██╗████████╗██╗██╗   ██╗███╗   ███╗
   ██╔══██╗██╔══██╗██╔══██╗██║╚══██╔═╝██║██║   ██║████╗ ████║
   ███████║██████╔╝██████╔╝██║   ██║   ██║██║   ██║██╔████╔██║
   ██╔══██║██╔══██╗██╔══██╗██║   ██║   ██║██║   ██║██║╚██╔╝██║
   ██║  ██║██║  ██║██████╔╝██║   ██║   ██║██║   ██║██║ ╚═╝ ██║
   ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚═╝   ╚═╝   ╚═╝ ╚═════╝ ╚═╝     ╚═╝
"""

    _console = Console()

    _prompt: PromptSession | None = None

    _help_system = HelpSystem()
    _help_renderer = HelpRenderer(_console)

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
    def output(
        cls,
        message: str,
    ) -> None:

        cls._console.print(message)

    @classmethod
    def info(
        cls,
        message: str,
    ) -> None:

        cls._console.print(
            f"[cyan]ℹ {message}[/cyan]"
        )

    @classmethod
    def success(
        cls,
        message: str,
    ) -> None:

        cls._console.print(
            f"[green]✔ {message}[/green]"
        )

    @classmethod
    def warning(
        cls,
        message: str,
    ) -> None:

        cls._console.print(
            f"[yellow]⚠ {message}[/yellow]"
        )

    @classmethod
    def error(
        cls,
        message: str,
    ) -> None:

        cls._console.print(
            f"[red]✖ {message}[/red]"
        )

    # ==========================================================
    # BRANDING
    # ==========================================================

    @classmethod
    def banner(cls) -> None:

        cls._console.print(

            Align.center(

                Panel.fit(

                    f"[bold #F5F5F5]"
                    f"{cls.BANNER}"
                    f"[/bold #F5F5F5]",

                    title=(
                        "[bold #B08D57]"
                        "ARBITRIUM"
                        "[/bold #B08D57]"
                    ),

                    subtitle=(
                        f"[italic #8C8C8C]"
                        f"v{cls.VERSION}"
                        f"[/italic #8C8C8C]"
                    ),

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
    def help(
        cls,
        command: str | None = None,
    ) -> None:
        """
        Exibe o sistema de ajuda.

        Sem argumento:
            Mostra todos os comandos.

        Com comando:
            Mostra os detalhes do comando informado.
        """

        if command is None:

            commands = cls._help_system.all()

            cls._help_renderer.render_all(
                commands,
            )

            return

        command_info = cls._help_system.get(
            command,
        )

        cls._help_renderer.render(
            command_info,
        )

    @classmethod
    def help_search(
        cls,
        query: str,
    ) -> None:
        """
        Procura comandos por nome ou descrição.
        """

        commands = cls._help_system.search(
            query,
        )

        cls._help_renderer.render_search(
            query,
            commands,
        )

    @classmethod
    def help_category(
        cls,
        category: str,
    ) -> None:
        """
        Mostra os comandos de uma categoria.
        """

        commands = cls._help_system.category(
            category,
        )

        cls._help_renderer.render_category(
            category,
            commands,
        )

    @classmethod
    def help_categories(cls) -> None:
        """
        Mostra todas as categorias disponíveis.
        """

        categories = cls._help_system.categories()

        cls._help_renderer.render_categories(
            categories,
        )

    # ==========================================================
    # COMMAND NOT FOUND
    # ==========================================================

    @classmethod
    def command_not_found(
        cls,
        command: str,
        commands: list[CommandInfo],
    ) -> None:

        cls.error(
            f"Comando desconhecido: '{command}'"
        )

        names = [
            info.name
            for info in commands
        ]

        suggestions = get_close_matches(
            command,
            names,
            n=3,
            cutoff=0.6,
        )

        if not suggestions:
            return

        cls._console.print()

        cls._console.print(
            "[bold #B08D57]"
            "Você quis dizer?"
            "[/bold #B08D57]"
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
            "[yellow]"
            "Encerrando Arbitrium..."
            "[/yellow]"
        )