from .exceptions import ValidationError


class Validators:

    @staticmethod
    def no_args(args: list[str]) -> None:
        if args:
            raise ValidationError(
                "Este comando não aceita argumentos."
            )

    @staticmethod
    def one_path(args: list[str]) -> None:
        if len(args) != 1:
            raise ValidationError(
                "Esperado um caminho."
            )

    @staticmethod
    def one_host(args: list[str]) -> None:
        if len(args) != 1:
            raise ValidationError(
                "Esperado um host."
            )

    @staticmethod
    def one_process(args: list[str]) -> None:
        if len(args) != 1:
            raise ValidationError(
                "Esperado o nome ou PID do processo."
            )

    @staticmethod
    def one_service(args: list[str]) -> None:
        if len(args) != 1:
            raise ValidationError(
                "Esperado o nome do serviço."
            )

    @staticmethod
    def one_module(args: list[str]) -> None:
        if len(args) != 1:
            raise ValidationError(
                "Esperado o nome do módulo."
            )