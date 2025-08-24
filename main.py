# Importa os módulos que contêm a lógica de negócio
import gerenciador_pacientes
import gerenciador_consultas

# Módulos padrão do Python para melhorar a experiência do usuário
import os
import platform
import time

def limpar_tela():
    """
    Limpa a tela do terminal para uma melhor experiência de usuário.
    
    """
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

def pausar_e_limpar():
    """
    Pausa a execução até o usuário pressionar Enter e depois limpa a tela.

    """
    input("\nPressione Enter para continuar...")
    limpar_tela()

def submenu_listar_pacientes():
    """
    Exibe um submenu para escolher o tipo de listagem de pacientes.
    
    """
    while True:
        limpar_tela()
        print("--- Opções de Listagem de Pacientes ---")
        print("1. Listar Apenas Pacientes Ativos")
        print("2. Listar Todos (Incluindo Inativos)")
        print("3. Voltar")
        
        sub_escolha = input("\nEscolha uma opção: ")

        if sub_escolha == '1':

            gerenciador_pacientes.listar_pacientes()
            pausar_e_limpar()

        elif sub_escolha == '2':

            gerenciador_pacientes.listar_pacientes(incluir_inativos=True)
            pausar_e_limpar()
        elif sub_escolha == '3':

            break
        else:

            print("❌ Opção inválida. Tente novamente.")
            time.sleep(2)

def menu_pacientes():
    """
    Exibe o submenu de gerenciamento de pacientes e lida com a escolha do usuário.

    """
    while True:
        limpar_tela()
        print("--- Gestão de Pacientes ---")
        print("1. Adicionar Paciente")
        print("2. Listar Pacientes")
        print("3. Atualizar Paciente")
        print("4. Remover (Inativar) Paciente")
        print("5. Voltar ao Menu Principal")
        
        escolha = input("\nEscolha uma opção: ")
        
        if escolha == '1':
            gerenciador_pacientes.adicionar_paciente()
            pausar_e_limpar()
        elif escolha == '2':
            submenu_listar_pacientes()
        elif escolha == '3':
            gerenciador_pacientes.atualizar_paciente()
            pausar_e_limpar()
        elif escolha == '4':
            gerenciador_pacientes.remover_paciente()
            pausar_e_limpar()
        elif escolha == '5':
            break # Quebra o loop e volta para o menu principal
        else:
            print("❌ Opção inválida. Tente novamente.")
            time.sleep(2) # Pausa por 2 segundos para o usuário ler a mensagem

def submenu_listar_consultas():
    """
    Exibe um submenu para escolher o tipo de listagem de consultas.

    """
    while True:
        limpar_tela()
        print("--- Opções de Listagem de Consultas ---")
        print("1. Listar Todas as Consultas")
        print("2. Listar Apenas Agendadas")
        print("3. Listar Apenas Realizadas")
        print("4. Listar Apenas Canceladas")
        print("5. Voltar")
        
        sub_escolha = input("\nEscolha uma opção: ")

        if sub_escolha == '1':
            gerenciador_consultas.listar_consultas()
            pausar_e_limpar()
        elif sub_escolha == '2':
            gerenciador_consultas.listar_consultas(filtro_status='agendada')
            pausar_e_limpar()
        elif sub_escolha == '3':
            gerenciador_consultas.listar_consultas(filtro_status='realizada')
            pausar_e_limpar()
        elif sub_escolha == '4':
            gerenciador_consultas.listar_consultas(filtro_status='cancelada')
            pausar_e_limpar()
        elif sub_escolha == '5':
            break
        else:
            print("❌ Opção inválida. Tente novamente.")
            time.sleep(2)

def menu_consultas():
    """
    Exibe o submenu de gerenciamento de consultas e lida com a escolha do usuário.

    """
    while True:
        limpar_tela()
        print("--- Gestão de Consultas ---")
        print("1. Agendar Consulta")
        print("2. Listar Todas as Consultas")
        print("3. Marcar Consulta como Realizada")
        print("4. Cancelar Consulta")
        print("5. Voltar ao Menu Principal")
        
        escolha = input("\nEscolha uma opção: ")

        if escolha == '1':
            gerenciador_consultas.agendar_consulta()
            pausar_e_limpar()
        elif escolha == '2':
            submenu_listar_consultas()
        elif escolha == '3':
            gerenciador_consultas.marcar_consulta_realizada()
            pausar_e_limpar()
        elif escolha == '4':
            gerenciador_consultas.cancelar_consulta()
            pausar_e_limpar()
        elif escolha == '5':
            break
        else:
            print("❌ Opção inválida. Tente novamente.")
            time.sleep(2)

def main():
    """
    Função principal que executa o menu principal do sistema e gerencia a navegação.

    """
    while True:
        limpar_tela()
        print("===================================================")
        print("   Sistema de Gestão de Clínica Odontológica     ")
        print("===================================================")
        print("\nMenu Principal:")
        print("1. Gerenciar Pacientes")
        print("2. Gerenciar Consultas")
        print("3. Sair")
        
        escolha = input("\nEscolha uma opção: ")
        
        if escolha == '1':
            menu_pacientes()
        elif escolha == '2':
            menu_consultas()
        elif escolha == '3':
            limpar_tela()
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("❌ Opção inválida. Por favor, escolha uma opção válida.")
            time.sleep(2)

if __name__ == "__main__":
    main()