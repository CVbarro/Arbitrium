from __future__ import annotations


class AliasRegistry:
    """
    Registro global de aliases do Arbitrium.

    Mantém o mapeamento entre comandos externos
    conhecidos pelo usuário e os comandos internos
    do Arbitrium.
    """

    _ALIASES: dict[str, str] = {

        # ======================================================
        # Navegação
        # ======================================================

        "ls": "filii",
        "dir": "filii",
        "cd": "loco",
        "pwd": "ubi",

        # ======================================================
        # Arquivos
        # ======================================================

        "cp": "copia",
        "mv": "move",
        "rm": "tolle",
        "touch": "novum",
        "test": "proba",

        # ======================================================
        # Conteúdo
        # ======================================================

        "cat": "lege",
        "grep": "quaere",

        # ======================================================
        # Processos
        # ======================================================

        "ps": "operae",
        "kill": "siste",

        # ======================================================
        # Serviços
        # ======================================================

        "services": "servitia",

        # ======================================================
        # Rede
        # ======================================================

        "ping": "nexus",
        "curl": "voca",

        # ======================================================
        # Shell
        # ======================================================

        "clear": "purga",
        "history": "historia",
        "help": "auxilium",
        "commands": "mandatum",
        "exit": "exi",
    }

    # ==========================================================
    # GET
    # ==========================================================

    @classmethod
    def get(
        cls,
        alias: str,
    ) -> str | None:

        return cls._ALIASES.get(
            alias.lower(),
        )

    # ==========================================================
    # EXISTS
    # ==========================================================

    @classmethod
    def exists(
        cls,
        alias: str,
    ) -> bool:

        return alias.lower() in cls._ALIASES

    # ==========================================================
    # ALL
    # ==========================================================

    @classmethod
    def all(
        cls,
    ) -> dict[str, str]:

        return dict(
            cls._ALIASES,
        )