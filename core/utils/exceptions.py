class ArbitriumError(Exception):
    """Erro base do Arbitrium."""


class TranslationError(ArbitriumError):
    """Erro de tradução."""


class ValidationError(ArbitriumError):
    """Erro de validação."""


class ExecutionError(ArbitriumError):
    """Erro de execução."""