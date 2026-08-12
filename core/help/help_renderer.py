from __future__ import annotations

from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from core.commands import CommandInfo


class HelpRenderer:
    """
    Responsável exclusivamente pela apresentação visual
    do sistema de ajuda do Arbitrium.

    Não consulta o CommandRegistry e não possui lógica
    de busca, resolução ou filtragem de comandos.
    """

    TITLE_COLOR = "#B08D57"
    BORDER_COLOR = "#4A4A4A"
    TEXT_COLOR = "white"

    def __init__(
        self,
        console: Console | None = None,
    ) -> None:

        self.console = console or Console()

    # ==========================================================
    # COMANDO INDIVIDUAL
    # ==========================================================

    def render(
        self,
        command: CommandInfo,
    ) -> None:
        """
        Renderiza os detalhes de um único comando.
        """

        table = Table(
            show_header=False,
            box=None,
            padding=(0, 1),
        )

        self._add_detail_row(
            table,
            "Comando",
            command.name,
        )

        self._add_detail_row(
            table,
            "Descrição",
            command.description,
        )

        self._add_detail_row(
            table,
            "Categoria",
            command.category,
        )

        # ------------------------------------------------------
        # Targets
        # ------------------------------------------------------

        if command.command is not None:

            targets = command.command.available_targets()

            if targets:

                target_names = ", ".join(
                    target.value
                    for target in targets
                )

                self._add_detail_row(
                    table,
                    "Targets",
                    target_names,
                )

        # ------------------------------------------------------
        # Builtin
        # ------------------------------------------------------

        if command.builtin is not None:

            self._add_detail_row(
                table,
                "Builtin",
                command.builtin.value,
            )

        # ------------------------------------------------------
        # Validator
        # ------------------------------------------------------

        if command.validator is not None:

            self._add_detail_row(
                table,
                "Validação",
                "Possui validação de argumentos",
            )

        self.console.print(
            Panel(
                table,
                title=(
                    f"[bold {self.TITLE_COLOR}]"
                    "Help"
                    f"[/bold {self.TITLE_COLOR}]"
                ),
                border_style=self.BORDER_COLOR,
                box=box.ROUNDED,
                expand=False,
                padding=(1, 2),
            )
        )

    # ==========================================================
    # TODOS OS COMANDOS
    # ==========================================================

    def render_all(
        self,
        commands: list[CommandInfo],
    ) -> None:
        """
        Renderiza todos os comandos agrupados por categoria.
        """

        self.console.print()

        self.console.print(
            Panel(
                (
                    f"[bold {self.TITLE_COLOR}]"
                    "Comandos disponíveis"
                    f"[/bold {self.TITLE_COLOR}]"
                ),
                title=(
                    f"[bold {self.TITLE_COLOR}]"
                    "Help"
                    f"[/bold {self.TITLE_COLOR}]"
                ),
                border_style=self.BORDER_COLOR,
                box=box.ROUNDED,
                expand=False,
            )
        )

        categories = self._group_by_category(
            commands,
        )

        for category in sorted(
            categories,
            key=str.lower,
        ):

            self.render_category(
                category,
                categories[category],
            )

    # ==========================================================
    # CATEGORIA
    # ==========================================================

    def render_category(
        self,
        category: str,
        commands: list[CommandInfo],
    ) -> None:
        """
        Renderiza todos os comandos pertencentes
        a uma categoria.
        """

        table = Table(
            title=(
                f"[bold {self.TITLE_COLOR}]"
                f"{category}"
                f"[/bold {self.TITLE_COLOR}]"
            ),
            border_style=self.BORDER_COLOR,
            header_style="bold white",
            box=box.ROUNDED,
        )

        table.add_column(
            "Comando",
            style=self.TITLE_COLOR,
            no_wrap=True,
        )

        table.add_column(
            "Descrição",
            style=self.TEXT_COLOR,
        )

        for command in sorted(
            commands,
            key=lambda item: item.name.lower(),
        ):

            table.add_row(
                command.name,
                command.description,
            )

        self.console.print(table)

    # ==========================================================
    # BUSCA
    # ==========================================================

    def render_search(
        self,
        query: str,
        commands: list[CommandInfo],
    ) -> None:
        """
        Renderiza os resultados de uma busca.
        """

        self.console.print()

        if not commands:

            self.console.print(
                Panel(
                    (
                        "Nenhum comando encontrado para "
                        f"[bold]{query}[/bold]."
                    ),
                    title=(
                        f"[bold {self.TITLE_COLOR}]"
                        "Help"
                        f"[/bold {self.TITLE_COLOR}]"
                    ),
                    border_style=self.BORDER_COLOR,
                    box=box.ROUNDED,
                    expand=False,
                )
            )

            return

        table = Table(
            title=(
                f"[bold {self.TITLE_COLOR}]"
                f"Resultados para '{query}'"
                f"[/bold {self.TITLE_COLOR}]"
            ),
            border_style=self.BORDER_COLOR,
            header_style="bold white",
            box=box.ROUNDED,
        )

        table.add_column(
            "Comando",
            style=self.TITLE_COLOR,
            no_wrap=True,
        )

        table.add_column(
            "Descrição",
            style=self.TEXT_COLOR,
        )

        table.add_column(
            "Categoria",
            style="dim",
        )

        for command in sorted(
            commands,
            key=lambda item: item.name.lower(),
        ):

            table.add_row(
                command.name,
                command.description,
                command.category,
            )

        self.console.print(table)

    # ==========================================================
    # CATEGORIAS DISPONÍVEIS
    # ==========================================================

    def render_categories(
        self,
        categories: list[str],
    ) -> None:
        """
        Renderiza todas as categorias disponíveis.
        """

        self.console.print()

        if not categories:

            self.console.print(
                Panel(
                    "Nenhuma categoria disponível.",
                    title=(
                        f"[bold {self.TITLE_COLOR}]"
                        "Help"
                        f"[/bold {self.TITLE_COLOR}]"
                    ),
                    border_style=self.BORDER_COLOR,
                    box=box.ROUNDED,
                    expand=False,
                )
            )

            return

        table = Table(
            title=(
                f"[bold {self.TITLE_COLOR}]"
                "Categorias"
                f"[/bold {self.TITLE_COLOR}]"
            ),
            border_style=self.BORDER_COLOR,
            header_style="bold white",
            box=box.ROUNDED,
        )

        table.add_column(
            "Categoria",
            style=self.TITLE_COLOR,
            no_wrap=True,
        )

        for category in sorted(
            categories,
            key=str.lower,
        ):

            table.add_row(category)

        self.console.print(table)

    # ==========================================================
    # HELPERS INTERNOS
    # ==========================================================

    @classmethod
    def _add_detail_row(
        cls,
        table: Table,
        label: str,
        value: str,
    ) -> None:
        """
        Adiciona uma linha à tabela de detalhes.
        """

        table.add_row(
            (
                f"[bold {cls.TITLE_COLOR}]"
                f"{label}"
                f"[/bold {cls.TITLE_COLOR}]"
            ),
            value,
        )

    @staticmethod
    def _group_by_category(
        commands: list[CommandInfo],
    ) -> dict[str, list[CommandInfo]]:
        """
        Agrupa comandos por categoria.

        Este método apenas prepara dados para renderização;
        não realiza consulta ou filtragem no registry.
        """

        categories: dict[
            str,
            list[CommandInfo],
        ] = {}

        for command in commands:

            categories.setdefault(
                command.category,
                [],
            ).append(command)

        return categories