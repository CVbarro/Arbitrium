import json
from pathlib import Path

from .context import Context


class Session: 
    def __init__(self, path: str = "~/.arbitrium_session.json") -> None:
        self.path = Path(path).expanduser()


    def save(self, context: Context) -> None:
        self.path.parent.mkdir(
        parents=True,
        exist_ok=True,
        )


        data = {
        "cwd": str(context.cwd),
        "history": context.history,
        "env": {
            k: v
            for k, v in context.env.items()
            if k.startswith("ARB_")
            },
        }
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False,
        )

    def load(self) -> dict:
        if not self.path.exists():
            return {}
        with self.path.open(encoding="utf-8") as f:
            return json.load(f) or {}

    def restore_into(self, context: Context) -> None:
        data = self.load()
        if "cwd" in data:
            cwd = Path(data["cwd"])

            if cwd.is_dir():
                context.cwd = cwd

        context.history = data.get("history", [])
        context.env.update(data.get("env", {}))