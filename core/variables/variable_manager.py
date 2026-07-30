from __future__ import annotations

from core.session import Context


class VariableManager:
    """
    Gerencia as variáveis da sessão do Arbitrium.
    """

    def __init__(
        self,
        context: Context,
    ) -> None:

        self._context = context

    def set(
        self,
        name: str,
        value: str,
    ) -> None:
        """
        Cria ou atualiza uma variável.
        """

        self._context.env[name] = value

    def get(
        self,
        name: str,
    ) -> str | None:
        """
        Retorna o valor da variável ou None.
        """

        return self._context.env.get(name)

    def remove(
        self,
        name: str,
    ) -> bool:
        """
        Remove uma variável.

        Retorna True caso exista.
        """

        if name not in self._context.env:
            return False

        del self._context.env[name]

        return True

    def exists(
        self,
        name: str,
    ) -> bool:

        return name in self._context.env

    def all(
        self,
    ) -> dict[str, str]:
        """
        Retorna uma cópia das variáveis.
        """

        return dict(self._context.env)

    def clear(
        self,
    ) -> None:
        """
        Remove todas as variáveis da sessão.
        """

        self._context.env.clear()