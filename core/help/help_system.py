from __future__ import annotations

from core.commands import CommandInfo, CommandRegistry
from core.utils import TranslationError


class HelpSystem:
    """
    Responsável por consultar e filtrar as informações
    de ajuda dos comandos registrados no Arbitrium.

    Não possui responsabilidade de apresentação.
    """

    # ==========================================================
    # COMANDO
    # ==========================================================

    @staticmethod
    def get(
        command: str,
    ) -> CommandInfo:

        command = command.strip().lower()

        if not command:
            raise TranslationError(
                "O comando não pode ser vazio."
            )

        info = CommandRegistry.get(command)

        if info is None:
            raise TranslationError(
                f"Comando '{command}' não encontrado."
            )

        return info

    # ==========================================================
    # TODOS OS COMANDOS
    # ==========================================================

    @staticmethod
    def all() -> list[CommandInfo]:
        """
        Retorna todos os comandos registrados.
        """

        return sorted(
            CommandRegistry.COMMANDS.values(),
            key=lambda command: command.name.lower(),
        )

    # ==========================================================
    # CATEGORIA
    # ==========================================================

    @staticmethod
    def category(
        category: str,
    ) -> list[CommandInfo]:
        """
        Retorna os comandos pertencentes a uma categoria.
        """

        category = category.strip().lower()

        if not category:
            return []

        return sorted(
            (
                command
                for command
                in CommandRegistry.COMMANDS.values()
                if command.category.lower() == category
            ),
            key=lambda command: command.name.lower(),
        )

    # ==========================================================
    # CATEGORIAS
    # ==========================================================

    @staticmethod
    def categories() -> list[str]:
        """
        Retorna todas as categorias disponíveis.
        """

        return sorted(
            {
                command.category
                for command
                in CommandRegistry.COMMANDS.values()
            },
            key=str.lower,
        )

    # ==========================================================
    # BUSCA
    # ==========================================================

    @staticmethod
    def search(
        query: str,
    ) -> list[CommandInfo]:
        """
        Procura comandos pelo nome ou descrição.

        A busca não diferencia maiúsculas e minúsculas.
        """

        query = query.strip().lower()

        if not query:
            return []

        return sorted(
            (
                command
                for command
                in CommandRegistry.COMMANDS.values()
                if (
                    query in command.name.lower()
                    or query in command.description.lower()
                )
            ),
            key=lambda command: command.name.lower(),
        )

    # ==========================================================
    # EXISTÊNCIA
    # ==========================================================

    @staticmethod
    def exists(
        command: str,
    ) -> bool:
        """
        Verifica se um comando possui registro no Arbitrium.
        """

        command = command.strip().lower()

        if not command:
            return False

        return command in CommandRegistry.COMMANDS

    # ==========================================================
    # BUILTINS
    # ==========================================================

    @staticmethod
    def builtins() -> list[CommandInfo]:
        """
        Retorna somente os comandos que possuem builtin.
        """

        return sorted(
            (
                command
                for command
                in CommandRegistry.COMMANDS.values()
                if command.builtin is not None
            ),
            key=lambda command: command.name.lower(),
        )

    # ==========================================================
    # TARGETS
    # ==========================================================

    @staticmethod
    def for_target(
        target,
    ) -> list[CommandInfo]:
        """
        Retorna comandos que possuem implementação
        para o target informado.
        """

        return sorted(
            (
                command
                for command
                in CommandRegistry.COMMANDS.values()
                if (
                    command.command is not None
                    and command.command.supports(target)
                )
            ),
            key=lambda command: command.name.lower(),
        )