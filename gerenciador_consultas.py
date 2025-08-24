# Importamos o módulo de pacientes para ter acesso à sua lista e funções
import gerenciador_pacientes

# "Banco de dados" em memória para as consultas.
# Cada consulta será um dicionário: {'id_consulta', 'id_paciente', 'data', 'hora', 'descricao', 'status'}
# Status pode ser: 'agendada', 'realizada', 'cancelada'
consultas = []

_proximo_id_consulta = 101

def _encontrar_consulta_por_id(id_consulta):
    """

    Função auxiliar para encontrar uma consulta pelo seu ID na lista de consultas.

    Args:
        id_consulta (int): O ID da consulta a ser encontrada.

    Returns:
        dict: O dicionário da consulta se encontrada, caso contrário, None.

    """
    for consulta in consultas:
        if consulta['id_consulta'] == id_consulta:
            return consulta
    return None

def agendar_consulta():
    """
    Agenda uma nova consulta para um paciente existente e ativo.

    """
    global _proximo_id_consulta
    print("\n--- Agendar Nova Consulta ---")

    print("Pacientes ativos disponíveis:")
    gerenciador_pacientes.listar_pacientes()

    pacientes_ativos = [p for p in gerenciador_pacientes.pacientes if p['ativo']]
    if not pacientes_ativos:
        print("\n❌ Não é possível agendar consultas, pois não há pacientes ativos.")
        return

    id_paciente_str = input("\nDigite o ID do paciente para a consulta: ")
    try:
        id_paciente = int(id_paciente_str)
    except ValueError:
        print("\n❌ Erro: ID do paciente inválido.")
        return

    paciente = gerenciador_pacientes._encontrar_paciente_por_id(id_paciente)
    if not paciente or not paciente['ativo']:
        print(f"\n❌ Erro: Paciente com ID {id_paciente} não encontrado ou inativo.")
        return

    data = input("Digite a data da consulta (DD/MM/AAAA): ")
    hora = input("Digite a hora da consulta (HH:MM): ")
    descricao = input("Digite a descrição/motivo da consulta: ")

    if not data or not hora or not descricao:
        print("\n❌ Erro: Data, hora e descrição são campos obrigatórios.")
        return

    nova_consulta = {
        'id_consulta': _proximo_id_consulta,
        'id_paciente': id_paciente,
        'data': data,
        'hora': hora,
        'descricao': descricao,
        'status': 'agendada'
    }

    consultas.append(nova_consulta)
    _proximo_id_consulta += 1

    print(f"\n✅ Consulta para '{paciente['nome']}' agendada com sucesso para {data} às {hora}.")

def listar_consultas(filtro_status=None):
    """
    Exibe uma lista formatada de consultas.
    Pode, opcionalmente, filtrar as consultas por um status específico.

    Args:
        filtro_status (str, optional): O status pelo qual as consultas devem ser filtradas ('agendada', 'realizada',
        'cancelada'). Se None, todas as consultas são exibidas. O padrão é None.
                                       
    """
    titulo = "\n--- Lista de Todas as Consultas ---"
    
    consultas_a_mostrar = consultas

    if filtro_status:

        if filtro_status not in ['agendada', 'realizada', 'cancelada']:
            print(f"\n❌ Erro: Status de filtro '{filtro_status}' é inválido.")
            return
            
        titulo = f"\n--- Lista de Consultas com Status: {filtro_status.capitalize()} ---"
        consultas_a_mostrar = [c for c in consultas if c['status'] == filtro_status]

    print(titulo)

    if not consultas_a_mostrar:
        print("Nenhuma consulta encontrada com este critério.")
        return
    
    print(f"{'ID':<5} | {'Data':<12} | {'Hora':<8} | {'Paciente':<25} | {'Status':<12} | {'Descrição'}")
    print("-" * 100)

    for consulta in sorted(consultas_a_mostrar, key=lambda c: c['data']):
        paciente = gerenciador_pacientes._encontrar_paciente_por_id(consulta['id_paciente'])
        nome_paciente = paciente['nome'] if paciente else "PACIENTE NÃO ENCONTRADO"
        
        print(f"{consulta['id_consulta']:<5} | {consulta['data']:<12} | {consulta['hora']:<8} | {nome_paciente:<25} | {consulta['status'].capitalize():<12} | {consulta['descricao']}")

def _listar_consultas_por_status(status, titulo):
    """
    Função auxiliar para listar consultas com um status específico.

    """
    print(titulo)
    
    consultas_filtradas = [c for c in consultas if c['status'] == status]

    if not consultas_filtradas:
        print(f"Nenhuma consulta com status '{status}'.")
        return None 

    print(f"{'ID':<5} | {'Data':<12} | {'Paciente':<25}")
    print("-" * 50)
    for c in consultas_filtradas:
        paciente = gerenciador_pacientes._encontrar_paciente_por_id(c['id_paciente'])
        nome_paciente = paciente['nome'] if paciente else "N/A"
        print(f"{c['id_consulta']:<5} | {c['data']:<12} | {nome_paciente:<25}")
    
    return consultas_filtradas 

def marcar_consulta_realizada():
    """
    Altera o status de uma consulta 'agendada' para 'realizada'.

    """
    consultas_agendadas = _listar_consultas_por_status('agendada', "\n--- Consultas Agendadas para Marcar como Realizadas ---")
    if not consultas_agendadas:
        return

    id_str = input("\nDigite o ID da consulta para marcar como realizada: ")
    try:
        id_alvo = int(id_str)
    except ValueError:
        print("\n❌ Erro: ID inválido.")
        return
        
    consulta = _encontrar_consulta_por_id(id_alvo)
    if consulta and consulta['status'] == 'agendada':
        consulta['status'] = 'realizada'
        print(f"\n✅ Consulta {id_alvo} marcada como realizada com sucesso.")
    else:
        print(f"\n❌ Erro: Consulta com ID {id_alvo} não encontrada ou não está agendada.")

def cancelar_consulta():
    """
    Altera o status de uma consulta 'agendada' para 'cancelada'.

    """
    consultas_agendadas = _listar_consultas_por_status('agendada', "\n--- Consultas Agendadas para Cancelar ---")
    if not consultas_agendadas:
        return

    id_str = input("\nDigite o ID da consulta que deseja cancelar: ")
    try:
        id_alvo = int(id_str)
    except ValueError:
        print("\n❌ Erro: ID inválido.")
        return
        
    consulta = _encontrar_consulta_por_id(id_alvo)
    if consulta and consulta['status'] == 'agendada':
        confirmacao = input(f"Tem certeza que deseja cancelar a consulta {id_alvo}? (s/n): ").lower()
        if confirmacao == 's':
            consulta['status'] = 'cancelada'
            print(f"\n✅ Consulta {id_alvo} foi cancelada.")
        else:
            print("\nOperação cancelada.")
    else:
        print(f"\n❌ Erro: Consulta com ID {id_alvo} não encontrada ou não está agendada.")