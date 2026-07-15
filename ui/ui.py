from rich.panel import Panel
from rich.align import Align
from rich.console import Console
from rich import box
from rich.prompt import Prompt 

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
        entry = Prompt.ask(
        "[bold #B08D57]ARBITRIUM[/bold #B08D57] [dim]>[/dim]"
    )
        return entry
    
    @staticmethod
    def exitArb():
        console.print(
    "[yellow]Encerrando Arbitrium...[/yellow]"
    )
    