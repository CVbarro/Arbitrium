from ..utils import Validators
from .command_info import CommandInfo


class CommandRegistry:
    COMMANDS: dict[str, CommandInfo] = {

        # Navegação e arquivos

        "filii": CommandInfo(
            name="filii",
            powershell="Get-ChildItem",
            description="Lista arquivos e diretórios.",
            category="Navegação e arquivos",
        ),

        "loco": CommandInfo(
            name="loco",
            powershell="Set-Location",
            description="Altera o diretório atual.",
            category="Navegação e arquivos",
            validator=Validators.one_path,
            builtin="cd",
        ),

        "ubi": CommandInfo(
            name="ubi",
            powershell="Get-Location",
            description="Mostra qual é o diretório atual.",
            category="Navegação e arquivos",
            validator=Validators.no_args,
            builtin="pwd",
        ),

        "copia": CommandInfo(
            name="copia",
            powershell="Copy-Item",
            description="Copia arquivos ou pastas de um local para outro.",
            category="Navegação e arquivos",
        ),

        "move": CommandInfo(
            name="move",
            powershell="Move-Item",
            description="Move ou renomeia arquivos e pastas.",
            category="Navegação e arquivos",
        ),

        "tolle": CommandInfo(
            name="tolle",
            powershell="Remove-Item",
            description="Remove (apaga) arquivos ou pastas.",
            category="Navegação e arquivos",
        ),

        "novum": CommandInfo(
            name="novum",
            powershell="New-Item",
            description="Cria um novo arquivo, pasta ou outro tipo de item.",
            category="Navegação e arquivos",
        ),

        "proba": CommandInfo(
            name="proba",
            powershell="Test-Path",
            description="Verifica se um caminho/arquivo existe.",
            category="Navegação e arquivos",
            validator=Validators.one_path,
        ),

        # Conteúdo de arquivos

        "lege": CommandInfo(
            name="lege",
            powershell="Get-Content",
            description="Lê e exibe o conteúdo de um arquivo.",
            category="Conteúdo de arquivos",
            validator=Validators.one_path,
        ),

        "quaere": CommandInfo(
            name="quaere",
            powershell="Select-String",
            description="Busca um texto/padrão dentro de arquivos (como grep).",
            category="Conteúdo de arquivos",
        ),

        # Processos e serviços

        "operae": CommandInfo(
            name="operae",
            powershell="Get-Process",
            description="Lista os processos em execução no sistema.",
            category="Processos e serviços",
        ),

        "siste": CommandInfo(
            name="siste",
            powershell="Stop-Process",
            description="Encerra (mata) um processo em execução.",
            category="Processos e serviços",
            validator=Validators.one_process,
        ),

        "servitia": CommandInfo(
            name="servitia",
            powershell="Get-Service",
            description="Lista os serviços do Windows e seus status.",
            category="Processos e serviços",
        ),

        "incipe": CommandInfo(
            name="incipe",
            powershell="Start-Service",
            description="Inicia um serviço do Windows.",
            category="Processos e serviços",
            validator=Validators.one_service,
        ),

        "sistes": CommandInfo(
            name="sistes",
            powershell="Stop-Service",
            description="Para um serviço do Windows.",
            category="Processos e serviços",
            validator=Validators.one_service,
        ),

        # Variáveis e objetos

        "variabilis": CommandInfo(
            name="variabilis",
            powershell="Get-Variable",
            description="Mostra o valor de variáveis do PowerShell.",
            category="Variáveis e objetos",
            validator=Validators.no_args,
            builtin="variables",
        ),

        "ponevar": CommandInfo(
            name="ponevar",
            powershell="Set-Variable",
            description="Define ou altera o valor de uma variável.",
            category="Variáveis e objetos",
            builtin="export",
        ),

        "ubires": CommandInfo(
            name="ubires",
            powershell="Where-Object",
            description="Filtra objetos de uma coleção com base em uma condição.",
            category="Variáveis e objetos",
        ),

        "elige": CommandInfo(
            name="elige",
            powershell="Select-Object",
            description="Seleciona propriedades específicas de um objeto.",
            category="Variáveis e objetos",
        ),

        "ordina": CommandInfo(
            name="ordina",
            powershell="Sort-Object",
            description="Ordena uma lista de objetos.",
            category="Variáveis e objetos",
        ),

        "singulis": CommandInfo(
            name="singulis",
            powershell="ForEach-Object",
            description="Executa uma ação para cada item de uma coleção.",
            category="Variáveis e objetos",
        ),

        "metire": CommandInfo(
            name="metire",
            powershell="Measure-Object",
            description="Calcula contagem, soma, média, mínimo e máximo.",
            category="Variáveis e objetos",
        ),

        # Sistema e rede

        "actorum": CommandInfo(
            name="actorum",
            powershell="Get-EventLog",
            description="Consulta logs de eventos clássicos do Windows.",
            category="Sistema e rede",
        ),

        "eventum": CommandInfo(
            name="eventum",
            powershell="Get-WinEvent",
            description="Consulta logs de eventos do Windows.",
            category="Sistema e rede",
        ),

        "nexus": CommandInfo(
            name="nexus",
            powershell="Test-Connection",
            description="Testa conectividade de rede com um host.",
            category="Sistema e rede",
            validator=Validators.one_host,
        ),

        "voca": CommandInfo(
            name="voca",
            powershell="Invoke-WebRequest",
            description="Faz uma requisição HTTP.",
            category="Sistema e rede",
            validator=Validators.one_host,
        ),

        "vocamet": CommandInfo(
            name="vocamet",
            powershell="Invoke-RestMethod",
            description="Faz chamadas a APIs REST.",
            category="Sistema e rede",
            validator=Validators.one_host,
        ),

        # Módulos e pacotes

        "modulum": CommandInfo(
            name="modulum",
            powershell="Get-Module",
            description="Lista os módulos carregados ou disponíveis.",
            category="Módulos e pacotes",
        ),

        "importa": CommandInfo(
            name="importa",
            powershell="Import-Module",
            description="Carrega um módulo.",
            category="Módulos e pacotes",
            validator=Validators.one_module,
        ),

        "insere": CommandInfo(
            name="insere",
            powershell="Install-Module",
            description="Instala um módulo.",
            category="Módulos e pacotes",
            validator=Validators.one_module,
        ),

        # Formatação e ajuda

        "tabula": CommandInfo(
            name="tabula",
            powershell="Format-Table",
            description="Exibe a saída em formato de tabela.",
            category="Formatação e ajuda",
        ),

        "indicem": CommandInfo(
            name="indicem",
            powershell="Format-List",
            description="Exibe a saída em formato de lista.",
            category="Formatação e ajuda",
        ),

        "chartam": CommandInfo(
            name="chartam",
            powershell="Out-File",
            description="Salva a saída em um arquivo.",
            category="Formatação e ajuda",
            validator=Validators.one_path,
        ),

        "auxilium": CommandInfo(
            name="auxilium",
            powershell="Get-Help",
            description="Mostra a documentação de um comando.",
            category="Formatação e ajuda",
        ),

        "mandatum": CommandInfo(
            name="mandatum",
            powershell="Get-Command",
            description="Lista os comandos disponíveis.",
            category="Formatação e ajuda",
        ),

        "membrum": CommandInfo(
            name="membrum",
            powershell="Get-Member",
            description="Mostra propriedades e métodos de um objeto.",
            category="Formatação e ajuda",
        ),

        #Shell

        "exi": CommandInfo(
            name="exi",
            powershell="exit",
            description="Encerra a sessão do Arbitrium.",
            category="Shell",
            builtin="exit",
        ),

        "purga": CommandInfo(
            name="purga",
            powershell="Clear-Host",
            description="Limpa a tela.",
            category="Shell",
            validator=Validators.no_args,
            builtin="clear",
        ),

        "removevar": CommandInfo(
            name="removevar",
            powershell="Remove-Variable",
            description="Remove uma variável.",
            category="Shell",
            validator=Validators.one_variable,  
            builtin="unset",
        ),

        "historia": CommandInfo(
            name="historia",
            powershell="Get-History",
            description="Exibe o histórico de comandos da sessão.",
            category="Shell",
            validator=Validators.no_args,
            builtin="history",
        ),
    }

    @classmethod
    def all(cls) -> dict[str, CommandInfo]:
        return cls.COMMANDS

    @classmethod
    def get(cls, command: str) -> CommandInfo | None:
        return cls.COMMANDS.get(command)

    @classmethod
    def exists(cls, command: str) -> bool:
        return command in cls.COMMANDS