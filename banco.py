clientes = []
proximo_id = 1

import json

def menu():
    print("\n=== MENU DO BANCO ===")
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Buscar cliente")
    print("4 - Atualizar cliente")
    print("5 - Mostrar estatísticas")
    print("6 - Deletar cliente")
    print("7 - Salvar dados")
    print("8 - Carregar dados")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ").strip()
    
    if not opcao.isdigit():
        print("Erro: digite apenas números.")
        return -1
    
    return int(opcao)

def cadastro_cliente():
    global proximo_id
    print("\n--- CADASTRO DE CLIENTE ---")
    nome = input("Nome: ")
    if not nome.strip():
        print("Erro: Nome não pode ficar vazio.")
        return None

    idade = input("Idade: ").strip()
    if not idade:
        print("Erro: Idade não pode ficar vazia.")
        return None
    if not idade.isdigit():
        print("Erro: Idade deve ser um número inteiro.")
        return None
    idade = int(idade)

    tipo_conta = input("Tipo de conta: ")
    if not tipo_conta.strip():
        print("Erro: Tipo da conta não pode ficar vazio.")
        return None

    cpf = input("CPF (somente números): ").strip()
    if not cpf.isdigit() or len(cpf) != 11:
        print("Erro: CPF deve ter 11 dígitos numéricos.")
        return None

    for cliente in clientes:
        if cliente["cpf"] == cpf:
            print("Erro: já existe um cliente com esse CPF.")
            return None

    saldo = input("Saldo Inicial: ").strip()
    if not saldo:
        print("Erro: Saldo não pode ficar vazio.")
        return None
    try:
        saldo = float(saldo)
    except ValueError:
        print("Erro: saldo deve ser um número.")
        return None

    return {
        "id": proximo_id,
        "nome": nome,
        "idade": idade,
        "tipo_conta": tipo_conta,
        "cpf": cpf,
        "saldo": saldo
    }

def listar():
    if not clientes:
        print("Nenhum cliente cadastrado ainda.")
        return

    print("\n--- LISTA DE CLIENTES ---")
    for cliente in clientes:
        print(f"ID: {cliente['id']}, Nome: {cliente['nome']}, CPF: {cliente['cpf']}, Tipo: {cliente['tipo_conta']}, Saldo: R${cliente['saldo']:.2f}")

def buscar_cliente():
    print("\n--- BUSCA DE CLIENTE ---")
    termo = input("Digite o ID ou CPF do cliente: ").strip()

    if not termo:
        print("Entrada vazia.")
        return

    encontrado = None
    for cliente in clientes:
        if termo.isdigit():
            if len(termo) == 11 and cliente["cpf"] == termo:
                encontrado = cliente
                break
            elif cliente["id"] == int(termo):
                encontrado = cliente
                break

    if encontrado:
        print("\n--- CLIENTE ENCONTRADO ---")
        print(f"ID: {encontrado['id']}")
        print(f"Nome: {encontrado['nome']}")
        print(f"Idade: {encontrado['idade']}")
        print(f"Tipo de conta: {encontrado['tipo_conta']}")
        print(f"CPF: {encontrado['cpf']}")
        print(f"Saldo: R${encontrado['saldo']:.2f}")
    else:
        print("Cliente não encontrado.")

def atualizar_cliente():
    print("\n--- ATUALIZAÇÃO DE CLIENTE ---")
    termo = input("Digite o ID ou CPF do cliente que deseja atualizar: ").strip()

    if not termo:
        print("Entrada vazia.")
        return

    encontrado = None
    for cliente in clientes:
        if termo.isdigit():
            if len(termo) == 11 and cliente["cpf"] == termo:
                encontrado = cliente
                break
            elif cliente["id"] == int(termo):
                encontrado = cliente
                break

    if not encontrado:
        print("Cliente não encontrado.")
        return

    print("\n--- DADOS ATUAIS ---")
    print(f"Nome: {encontrado['nome']}")
    print(f"Idade: {encontrado['idade']}")
    print(f"Tipo de conta: {encontrado['tipo_conta']}")
    print(f"Saldo: R${encontrado['saldo']:.2f}")

    print("\n--- ATUALIZAÇÃO ---")
    novo_nome = input("Novo nome (deixe vazio para manter): ").strip()
    nova_idade = input("Nova idade (deixe vazio para manter): ").strip()
    novo_tipo = input("Novo tipo de conta (deixe vazio para manter): ").strip()
    novo_saldo = input("Novo saldo (deixe vazio para manter): ").strip()

    if novo_nome:
        encontrado["nome"] = novo_nome

    if nova_idade:
        if not nova_idade.isdigit():
            print("Erro: idade deve ser número inteiro.")
        else:
            encontrado["idade"] = int(nova_idade)

    if novo_tipo:
        encontrado["tipo_conta"] = novo_tipo

    if novo_saldo:
        try:
            encontrado["saldo"] = float(novo_saldo)
        except ValueError:
            print("Erro: saldo inválido, mantendo o valor anterior.")

    print("\nCliente atualizado com sucesso!")

def deletar_cliente():
    print("\n--- DELETAR CLIENTE ---")
    termo = input("Digite o ID ou CPF do cliente que deseja deletar: ").strip()

    if not termo:
        print("Erro: entrada vazia.")
        return

    encontrado = None
    for cliente in clientes:
        if termo.isdigit():
            if len(termo) == 11 and cliente["cpf"] == termo:
                encontrado = cliente
                break
            elif cliente["id"] == int(termo):
                encontrado = cliente
                break

    if not encontrado:
        print("Cliente não encontrado.")
        return

    print("\n--- CLIENTE ENCONTRADO ---")
    print(f"ID: {encontrado['id']}")
    print(f"Nome: {encontrado['nome']}")
    print(f"CPF: {encontrado['cpf']}")
    print(f"Tipo de conta: {encontrado['tipo_conta']}")
    print(f"Saldo: R${encontrado['saldo']:.2f}")

    confirmar = input("\nTem certeza que deseja deletar este cliente? (S/N): ").strip().lower()
    if confirmar != "s":
        print("Operação cancelada.")
        return

    clientes.remove(encontrado)
    print(f"\nCliente {encontrado['nome']} removido com sucesso!")

def mostrar_estatisticas():
    print("\n--- ESTATÍSTICAS DO BANCO ---")
    if not clientes:
        print("Nenhum cliente cadastrado para mostrar estatísticas.")
        return

    total_clientes = len(clientes)
    total_saldos = sum(c["saldo"] for c in clientes)
    media_saldo = total_saldos / total_clientes

    maior_saldo = max(clientes, key=lambda c: c["saldo"])
    menor_saldo = min(clientes, key=lambda c: c["saldo"])

    print("\n=== ESTATÍSTICAS DO BANCO ===")
    print(f"Total de clientes: {total_clientes}")
    print(f"Soma total dos saldos: R${total_saldos:.2f}")
    print(f"Média de saldo: R${media_saldo:.2f}")
    print(f"Cliente com maior saldo: {maior_saldo['nome']} (R${maior_saldo['saldo']:.2f})")
    print(f"Cliente com menor saldo: {menor_saldo['nome']} (R${menor_saldo['saldo']:.2f})")

def salvar_dados():
    try:
        with open("clientes.json", "w", encoding="utf-8") as arquivo:
            json.dump(clientes, arquivo, indent=4, ensure_ascii=False)
        print(" Dados salvos com sucesso!")
    except Exception as e:
        print(f"Erro ao salvar os dados: {e}")

def carregar_dados():
    global clientes, proximo_id
    try:
        with open("clientes.json", "r", encoding="utf-8") as arquivo:
            clientes = json.load(arquivo)
        if clientes:
            proximo_id = max(c["id"] for c in clientes) + 1
        else:
            proximo_id = 1
        print(" Dados carregados com sucesso!")
    except FileNotFoundError:
        print(" Nenhum arquivo encontrado. Um novo será criado ao salvar.")
        clientes = []
    except Exception as e:
        print(f"Erro ao carregar os dados: {e}")


def main():
    global proximo_id
    carregar_dados()

    while True:
        opcao = menu()

        if opcao == 1:
            novo = cadastro_cliente()
            if novo:
                clientes.append(novo)
                proximo_id += 1
                print("Cliente cadastrado com sucesso!")

        elif opcao == 2:
            listar()
        
        elif opcao == 3:
            buscar_cliente()

        elif opcao == 4:
            atualizar_cliente()

        elif opcao == 5:
            mostrar_estatisticas()

        elif opcao == 6:
            deletar_cliente()

        elif opcao == 7:
            salvar_dados()

        elif opcao == 8:
            carregar_dados()

        elif opcao == 0:
            print("Saindo do sistema... Até mais!")
            break

        elif opcao == -1:
            pass

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()