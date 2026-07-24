from .exceptions import ValidationError


class Validators:

    @staticmethod
    def _expect_one(
        args: list[str],
        message: str,
    ) -> None:
        if len(args) != 1:
            raise ValidationError(message)

    @staticmethod
    def no_args(args: list[str]) -> None:
        if args:
            raise ValidationError(
                "Este comando não aceita argumentos."
            )

    @staticmethod
    def one_path(args: list[str]) -> None:
        Validators._expect_one(
            args,
            "Esperado um caminho.",
        )

    @staticmethod
    def one_host(args: list[str]) -> None:
        Validators._expect_one(
            args,
            "Esperado um host.",
        )

    @staticmethod
    def one_process(args: list[str]) -> None:
        Validators._expect_one(
            args,
            "Esperado o nome ou PID do processo.",
        )

    @staticmethod
    def one_service(args: list[str]) -> None:
        Validators._expect_one(
            args,
            "Esperado o nome do serviço.",
        )

    @staticmethod
    def one_module(args: list[str]) -> None:
        Validators._expect_one(
            args,
            "Esperado o nome do módulo.",
        )

    @staticmethod
    def one_variable(args: list[str]) -> None:
        if len(args) != 1:
            raise ValidationError(
                "Esperado o nome da variável."
            )