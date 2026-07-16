from rich.panel import Panel
from rich.align import Align
from rich.console import Console
from rich import box
from rich.prompt import Prompt 
from rich.table import Table

console = Console()

class UI:
    

    BANNER = r"""
        █████╗ ██████╗ ██████╗ ██╗████████╗██████╗ ██╗██╗   ██╗███╗   ███╗
       ██╔══██╗██╔══██╗██╔══██╗██║╚══██╔══╝██╔══██╗██║██║   ██║████╗ ████║
       ███████║██████╔╝██████╔╝██║   ██║   ██████╔╝██║██║   ██║██╔████╔██║
       ██╔══██║██╔══██╗██╔══██╗██║   ██║   ██╔══██╗██║██║   ██║██║╚██╔╝██║
       ██║  ██║██║  ██║██████╔╝██║   ██║   ██║  ██║██║╚██████╔╝██║ ╚═╝ ██║
       ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝ ╚═════╝ ╚═╝     ╚═╝
"""


    @staticmethod
    def banner():
        console.print()

        console.print(
            Align.center(
                Panel.fit(
                    f"[bold #F5F5F5]{UI.BANNER}[/bold #F5F5F5]",
                    title="[bold #B08D57]ARBITRIUM[/bold #B08D57]",
                    subtitle="[italic #8C8C8C]v0.1.0[/italic #8C8C8C]",
                    border_style="#4A4A4A",
                    box=box.DOUBLE,
                    padding=(1, 3),
            )
        )
    )
        

    @staticmethod
    def prompt() -> str:
        return console.input(
        "[bold #B08D57]ARBITRIUM[/bold #B08D57] [dim]> [/dim]"
    )
    
    @staticmethod
    def exit():
        console.print(
    "[yellow]Encerrando Arbitrium...[/yellow]"
    )
        
    @staticmethod
    def info(message: str):
        console.print(f"[cyan]ℹ {message}[/cyan]")

    @staticmethod
    def success(message: str):
        console.print(f"[green]✔ {message}[/green]")

    @staticmethod
    def warning(message: str):
        console.print(f"[yellow]⚠ {message}[/yellow]")

    @staticmethod
    def error(message: str):
        console.print(f"[red]✖ {message}[/red]")

    @staticmethod
    def output(message: str):
        console.print(message)

    @staticmethod
    def help(commands: dict) -> None:

        table = Table(
        title="[bold #B08D57]Comandos disponíveis[/bold #B08D57]",
        border_style="#4A4A4A",
        header_style="bold",
    )

        table.add_column("Comando", style="#B08D57")
        table.add_column("Descrição", style="white")

        for command, info in commands.items():
            table.add_row(command, info.description)

        table.add_row("ajuda", "Mostra esta ajuda")
        table.add_row("sair", "Encerra o programa")

        console.print(table)
    