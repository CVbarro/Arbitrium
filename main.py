from cmd.cli import CLI

import typer

from core import Executor, Shell
from ui import UI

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
