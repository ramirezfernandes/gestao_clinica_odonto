# "Banco de dados" em memória. Esta lista irá armazenar os dicionários de pacientes.
# Cada paciente será um dicionário: {'id', 'nome', 'telefone', 'ativo'.} 
pacientes = []

_proximo_id = 1

def _encontrar_paciente_por_id(id_paciente):
    """
    Busca um paciente na lista pelo seu ID único.

    Args:
        id_paciente (int): O ID do paciente a ser encontrado.

    Returns:
        dict or None: Um dicionário contendo os dados do paciente se encontrado,
        ou None caso nenhum paciente com o ID fornecido seja encontrado.

    """
    for paciente in pacientes:
        if paciente['id'] == id_paciente:
            return paciente
    return None

def adicionar_paciente():
    """
    Solicita os dados de um novo paciente ao usuário e o adiciona à lista.
    Gera um ID automático e define o paciente como 'ativo'.

    """
    global _proximo_id

    print("\n--- Adicionar Novo Paciente ---")
    nome = input("Digite o nome completo do paciente: ")
    telefone = input("Digite o telefone do paciente: ")

    # Validação para não aceitar campos vazios
    if not nome or not telefone:
        print("\n❌ Erro: Nome e telefone não podem ser vazios.")
        return

    novo_paciente = {
        'id': _proximo_id,
        'nome': nome,
        'telefone': telefone,
        'ativo': True 
    }

    pacientes.append(novo_paciente)
    _proximo_id += 1 

    print(f"\n✅ Paciente '{nome}' adicionado com sucesso! (ID: {novo_paciente['id']})")

def listar_pacientes(incluir_inativos=False):
    """
    Exibe uma lista formatada de pacientes.
    Por padrão, mostra apenas pacientes ativos.

    Args:
        incluir_inativos (bool, optional): Se True, a lista também incluirá os pacientes inativos.
        O padrão é False.

    """
    # Define o título da lista dinamicamente
    if incluir_inativos:
        print("\n--- Lista de Todos os Pacientes (Ativos e Inativos) ---")
        pacientes_a_mostrar = pacientes
    else:
        print("\n--- Lista de Pacientes Ativos ---")
        pacientes_a_mostrar = [p for p in pacientes if p['ativo']]

    if not pacientes_a_mostrar:
        print("Nenhum paciente para exibir com este critério.")
        return

    print(f"{'ID':<5} | {'Nome':<30} | {'Telefone':<15} | {'Status':<10}")
    print("-" * 70)

    for paciente in pacientes_a_mostrar:
        status = "Ativo" if paciente['ativo'] else "Inativo"
        print(f"{paciente['id']:<5} | {paciente['nome']:<30} | {paciente['telefone']:<15} | {status:<10}")

def atualizar_paciente():
    """
    
    Solicita o ID de um paciente e permite a atualização de seu nome e/ou telefone.

    """
    print("\n--- Atualizar Dados do Paciente ---")
    listar_pacientes()
    
    id_str = input("\nDigite o ID do paciente que deseja atualizar: ")

    try:
        id_alvo = int(id_str)
    except ValueError:
        print("\n❌ Erro: ID inválido. Por favor, digite um número.")
        return

    paciente = _encontrar_paciente_por_id(id_alvo)

    if paciente is None or not paciente['ativo']:
        print(f"\n❌ Erro: Paciente com ID {id_alvo} não encontrado ou inativo.")
        return

    print(f"\nEditando paciente: {paciente['nome']}. Pressione Enter para manter o valor atual.")
    
    novo_nome = input(f"Novo nome ({paciente['nome']}): ")
    novo_telefone = input(f"Novo telefone ({paciente['telefone']}): ")

    if novo_nome.strip():
        paciente['nome'] = novo_nome
    
    if novo_telefone.strip():
        paciente['telefone'] = novo_telefone

    print("\n✅ Dados do paciente atualizados com sucesso!")

def remover_paciente():
    """
    "Remove" um paciente alterando seu status de 'ativo' para 'False'.
    Esta é uma abordagem de "soft delete" para não perder o histórico.

    """
    print("\n--- Remover (Inativar) Paciente ---")
    listar_pacientes()

    id_str = input("\nDigite o ID do paciente que deseja remover (inativar): ")

    try:
        id_alvo = int(id_str)
    except ValueError:
        print("\n❌ Erro: ID inválido. Por favor, digite um número.")
        return

    paciente = _encontrar_paciente_por_id(id_alvo)

    if paciente is None or not paciente['ativo']:
        print(f"\n❌ Erro: Paciente com ID {id_alvo} não encontrado ou já está inativo.")
        return

    confirmacao = input(f"Tem certeza que deseja inativar o paciente '{paciente['nome']}'? (s/n): ").lower()

    if confirmacao == 's':
        paciente['ativo'] = False
        print(f"\n✅ Paciente '{paciente['nome']}' foi inativado com sucesso.")
    else:
        print("\nOperação cancelada.")