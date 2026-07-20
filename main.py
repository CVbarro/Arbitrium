import typer

from cli.cli import CLI
from core import Context, Executor, Session, Shell
from ui import UI

app = typer.Typer()


@app.callback()
def main():

    UI.banner()
    cli = CLI(
        wrapper=Shell(), 
        executor=Executor(), 
        context=Context(), 
        session=Session()
    )
    cli.menu()
    


if __name__ == "__main__":
    main()
