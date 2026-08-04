import json
from pathlib import Path

from ..commands import Target
from .context import Context


class Session:

    def __init__(
        self,
        path: str = "~/.arbitrium_session.json",
    ) -> None:

        self.path = Path(path).expanduser()

    # ---------------------------------------------------------
    # Persistência
    # ---------------------------------------------------------

    def save(
        self,
        context: Context,
    ) -> None:

        self.path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        data = {
            "cwd": str(context.cwd),
            "history": context.history,
            "target": context.target.value,
            "env": {
                key: value
                for key, value in context.env.items()
                if key.startswith("ARB_")
            },
        }

        with self.path.open(
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False,
            )

    # ---------------------------------------------------------
    # Leitura
    # ---------------------------------------------------------

    def load(
        self,
    ) -> dict:

        if not self.path.exists():
            return {}

        with self.path.open(
            encoding="utf-8",
        ) as file:

            return json.load(file) or {}

    # ---------------------------------------------------------
    # Restauração
    # ---------------------------------------------------------

    def restore_into(
        self,
        context: Context,
    ) -> None:

        data = self.load()

        if "cwd" in data:

            cwd = Path(data["cwd"])

            if cwd.is_dir():
                context.cwd = cwd

        context.history = data.get(
            "history",
            [],
        )

        context.env.update(
            data.get(
                "env",
                {},
            )
        )

        target = data.get("target")

        if target is not None:

            try:

                context.change_target(
                    Target(target),
                )

            except ValueError:
                pass