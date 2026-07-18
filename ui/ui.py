from rich import box
from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from core.commands import CommandInfo


class UI:
    
    VERSION = "0.1.2"

    BANNER = r"""
        █████╗ ██████╗ ██████╗ ██╗████████╗██████╗ ██╗██╗   ██╗███╗   ███╗
       ██╔══██╗██╔══██╗██╔══██╗██║╚══██╔══╝██╔══██╗██║██║   ██║████╗ ████║
       ███████║██████╔╝██████╔╝██║   ██║   ██████╔╝██║██║   ██║██╔████╔██║
       ██╔══██║██╔══██╗██╔══██╗██║   ██║   ██╔══██╗██║██║   ██║██║╚██╔╝██║
       ██║  ██║██║  ██║██████╔╝██║   ██║   ██║  ██║██║╚██████╔╝██║ ╚═╝ ██║
       ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝ ╚═════╝ ╚═╝     ╚═╝
"""

    _console = Console()

    @classmethod
    def prompt(cls) -> str:
        return cls._console.input(
        "[bold #B08D57]ARBITRIUM[/bold #B08D57] [dim]> [/dim]"
    )
    
    @classmethod
    def output(cls, message: str):
        cls._console.print(message)

    @classmethod
    def info(cls, message: str):
        cls._console.print(f"[cyan]ℹ {message}[/cyan]")

    @classmethod
    def success(cls, message: str):
        cls._console.print(f"[green]✔ {message}[/green]")

    @classmethod
    def warning(cls, message: str):
        cls._console.print(f"[yellow]⚠ {message}[/yellow]")

    @classmethod
    def error(cls, message: str):
        cls._console.print(f"[red]✖ {message}[/red]")

    @classmethod
    def banner(cls):
        UI._console.print()

        UI._console.print(
            Align.center(
                Panel.fit(
                    f"[bold #F5F5F5]{UI.BANNER}[/bold #F5F5F5]",
                    title="[bold #B08D57]ARBITRIUM[/bold #B08D57]",
                    subtitle=f"[italic #8C8C8C]v{cls.VERSION}[/italic #8C8C8C]",
                    border_style="#4A4A4A",
                    box=box.DOUBLE,
                    padding=(1, 3),
            )
        )
    )
        
    @classmethod
    def help(cls, commands: dict[str, CommandInfo]) -> None:

        table = Table(
        title="[bold #B08D57]Comandos disponíveis[/bold #B08D57]",
        border_style="#4A4A4A",
        header_style="bold",
    )

        table.add_column("Comando", style="#B08D57")
        table.add_column("Descrição", style="white")

        for command in sorted(commands):
            info = commands[command]
            table.add_row(command, info.description)

        table.add_row("ajuda", "Mostra esta ajuda")
        table.add_row("sair", "Encerra o programa")

        cls._console.print(table)
    
    @classmethod
    def exit(cls):
        cls._console.print(
    "[yellow]Encerrando Arbitrium...[/yellow]"
    )