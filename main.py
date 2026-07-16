from ui import UI
from cmd.cli import CLI
from core import Shell, Executor
import typer

app = typer.Typer()


@app.callback()
def main():
    wrapper = Shell()
    executor = Executor()


    UI.banner()
    cli = CLI(wrapper, executor)
    cli.menu()
    


if __name__ == "__main__":
    main()
