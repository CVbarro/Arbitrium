import typer

from cli import CLI
from core import Context, Session
from core.executor import Executor
from core.history import HistoryManager
from core.shell import Shell
from ui import UI

app = typer.Typer()


@app.callback()
def main():

    UI.banner()

    context = Context()

    session = Session()
    session.restore_into(context)

    history = HistoryManager(context)

    cli = CLI(
        shell=Shell(),
        executor=Executor(),
        context=context,
        session=session,
        history=history,
    )

    cli.menu()


if __name__ == "__main__":
    main()