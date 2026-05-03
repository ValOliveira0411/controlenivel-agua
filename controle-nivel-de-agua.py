# Importando biblioteca
from colorama import Fore, Style, init

# Inicializa o colorama
init(autoreset=True)

# Lista de níveis do reservatório
niveis_reservatorio = [1, 2, 3, 4, 5]

# Função que define mensagem e cor
def verificar_nivel(nivel):
    if nivel == 1:
        return Fore.RED + "Nível 1 - Muito baixo (CRÍTICO)"
    elif nivel == 2:
        return Fore.YELLOW + "Nível 2 - Baixo"
    elif nivel == 3:
        return Fore.GREEN + "Nível 3 - Médio"
    elif nivel == 4:
        return Fore.CYAN + "Nível 4 - Alto"
    elif nivel == 5:
        return Fore.BLUE + "Nível 5 - Muito alto (ALERTA)"
    else:
        return Fore.WHITE + "Nível desconhecido"

# Simulação do monitoramento
def monitorar_reservatorio():
    print("\n=== MONITORAMENTO DO RESERVATÓRIO ===\n")
    
    for nivel in niveis_reservatorio:
        mensagem = verificar_nivel(nivel)
        print(mensagem)
    
    print("\n=== FIM DO MONITORAMENTO ===")

# Executa o sistema
monitorar_reservatorio()