from .command_info import CommandInfo

class CommandRegistry():
    COMMANDS: dict[str, CommandInfo] = {

        #Navegação e arquivos
       "filii": CommandInfo(
            powershell="Get-ChildItem",
            description="Lista arquivos e diretórios.",
            category= "Navegação e arquivos"
        ),

        "loco": CommandInfo(
            powershell="Set-Location",
            description="Altera o diretório atual.",
            category="Navegação e arquivos"
        ),

        "ubi": CommandInfo(
            powershell="Get-Location",
            description="Mostra qual é o diretório atual",
            category="Navegação e arquivos"
        ),
        "copia": CommandInfo(
            powershell="Copy-Item",
            description="Copia arquivos ou pastas de um local para outro",
            category="Navegação e arquivos"
        ),
        "move": CommandInfo(
            powershell="Move-Item",
            description="Move ou renomeia arquivos e pastas",
            category="Navegação e arquivos"
        ),
        "tolle": CommandInfo(
            powershell="Remove-Item",
            description="Remove (apaga) arquivos ou pastas",
            category="Navegação e arquivos" 
        ),
        "novum": CommandInfo(
            powershell="New-Item",
            description="Cria um novo arquivo, pasta ou outro tipo de item",
            category="Navegação e arquivos"
        ),
        "proba": CommandInfo(
            powershell="Test-Path",
            description="Verifica se um caminho/arquivo existe",
            category="Navegação e arquivos"
        ),

        #Conteúdo de arquivos
        "lege": CommandInfo(
            powershell="Get-Content",
            description="Lê e exibe o conteúdo de um arquivo",
            category="Conteúdo de arquivos"
        ),
        "quaere": CommandInfo(
            powershell="Select-String",
            description="Busca um texto/padrão dentro de arquivos (como grep)",
            category="Conteúdo de arquivos"
        ),

        #Processos e serviços
        "operae": CommandInfo(
            powershell="Get-Process",
            description="Lista os processos em execução no sistema",
            category="Processos e serviços"
        ),
        "siste": CommandInfo(
            powershell="Stop-Process",
            description="Encerra (mata) um processo em execução",
            category="Processos e serviços"
        ),
        "servitia": CommandInfo(
            powershell="Get-Service",
            description="Lista os serviços do Windows e seus status",
            category="Processos e serviços"
        ),
        "incipe": CommandInfo(
            powershell="Start-Service",
            description="Inicia um serviço do Windows",
            category="Processos e serviços"
        ),
        "sistes": CommandInfo(
            powershell="Stop-Service",
            description="Para um serviço do Windows",
            category="Processos e serviços"
        ),

        #Variáveis e objetos
        "variabilis": CommandInfo(
            powershell="Get-Variable",
            description="Mostra o valor de variáveis do PowerShell",
            category="Variáveis e objetos"
        ),
        "ponevar": CommandInfo(
            powershell="Set-Variable",
            description="Define ou altera o valor de uma variável",
            category="Variáveis e objetos"
        ),
        "ubires": CommandInfo(
            powershell="Where-Object",
            description="Filtra objetos de uma coleção com base em uma condição",
            category="Variáveis e objetos"
        ),
        "elige": CommandInfo(
            powershell="Select-Object",
            description="Seleciona propriedades específicas de um objeto",
            category="Variáveis e objetos"
        ),
        "ordina": CommandInfo(
            powershell="Sort-Object",
            description="Ordena uma lista de objetos (crescente/decrescente)",
            category="Variáveis e objetos"
        ),
        "singulis": CommandInfo(
            powershell="ForEach-Object",
            description="Executa uma ação para cada item de uma coleção",
            category="Variáveis e objetos"
        ),
        "metire": CommandInfo(
            powershell="Measure-Object",
            description="Calcula contagem, soma, média, mínimo e máximo",
            category="Variáveis e objetos"
        ),

        #Sistema e rede
        "actorum": CommandInfo(
            powershell="Get-EventLog",
            description="Consulta logs de eventos clássicos do Windows",
            category="Sistema e rede"
        ),
        "eventum": CommandInfo(
            powershell="Get-WinEvent",
            description="Consulta logs de eventos (mais completo e moderno)",
            category="Sistema e rede"
        ),
        "nexus": CommandInfo(
            powershell="Test-Connection",
            description="Testa conectividade de rede com um host (tipo ping)",
            category="Sistema e rede"
        ),
        "voca": CommandInfo(
            powershell="Invoke-WebRequest",
            description="Faz uma requisição HTTP e retorna a resposta bruta",
            category="Sistema e rede"
        ),
        "vocamet": CommandInfo(
            powershell="Invoke-RestMethod",
            description="Faz chamadas a APIs REST e retorna dados já convertidos (ex: JSON)",
            category="Sistema e rede"
        ),

        #Módulos e pacotes
        "modulum": CommandInfo(
            powershell="Get-Module",
            description="Lista os módulos carregados ou disponíveis",
            category="Módulos e pacotes"
        ),
        "importa": CommandInfo(
            powershell="Import-Module",
            description="Carrega um módulo na sessão atual",
            category="Módulos e pacotes"
        ),
        "insere": CommandInfo(
            powershell="Install-Module",
            description="Instala um módulo a partir da PowerShell Gallery",
            category="Módulos e pacotes"
        ),

        #Formatação e ajuda
        "tabula": CommandInfo(
            powershell="Format-Table",
            description="Exibe a saída em formato de tabela",
            category="Formatação e ajuda"
        ),
        "indicem": CommandInfo(
            powershell="Format-List",
            description="Exibe a saída em formato de lista detalhada",
            category="Formatação e ajuda"
        ),
        "chartam": CommandInfo(
            powershell="Out-File",
            description="Salva a saída de um comando em um arquivo",
            category="Formatação e ajuda"
        ),
        "auxilium": CommandInfo(
            powershell="Get-Help",
            description="Mostra a documentação/ajuda de um comando",
            category="Formatação e ajuda"
        ),
        "mandatum": CommandInfo(
            powershell="Get-Command",
            description="Lista os comandos disponíveis no sistema",
            category="Formatação e ajuda"
        ),
        "membrum": CommandInfo(
            powershell="Get-Member",
            description="Mostra as propriedades e métodos de um objeto",
            category="Formatação e ajuda"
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