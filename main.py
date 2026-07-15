from ui import UI
from cmd.cli import CLI
import typer

app = typer.Typer()


@app.callback()
def main():
    UI.banner()
    cli = CLI()
    cli.menu()



if __name__ == "__main__":
    main()
