'''
CRIANDO SISTEMA BANCÁRIO - otimizar código -

    separar funções existentes (saque, depósito, extrato) em funções
    criar duas novas funções: cadastrar usuário(cliente) e cadastrar conta bancária

    -Função saque: receber argumentos por nome(keyword only). Sugestão de argumentos: saldo, valor, extrato, limite, numero_saques, limite_saques.
                    sugestão de retorno: saldo e extrato

    -Função depósito: receber argumentos por posição (positional only) Sugestão de argumentos: saldo, valor, extrato.
                    sugestão de retorno: saldo e extrato.

    -Função extrato: receber argumentos por posição e nome (positional only e keyword only).
                    argumentos posicionais: saldo
                    argumentos nomeados: extrato

    -Novas Funções:
        - Criar usuário(cliente): lista para usuário: nome, data de nascimento, cpf, endereço(string: logradouro, nro - bairro - cidade/sigla estado)
            Deve ser armazenado somente os números do CPF, não pode usuário com mesmo CPF

        - Criar conta(corrente): lista (agência, número da conta, usuário)
            Número da conta: deve ser sequencial, iniciando em 1
            Número da agência é fixo: "0001"
            Usuário pode ter mais de uma conta, mas uma conta pertence a somente um usuário

------
'dica: vincular usuário a uma conta, filtre a lista de usuários buscando o número do CPF informado para cada usuário da lista'
------
'''

import textwrap


def menu():

    menu = """\n
    =================MENU=================
    [d] \tDepositar
    [s] \tSacar
    [e] \tExtrato
    [nc]\tNova Conta
    [lc]\tListar Contas
    [nu]\tNovo Usuário
    [lu]\tListar Usuários
    [q] \tSair
    
    => """
    return input(textwrap.dedent(menu)) # organiza bem e identa o texto que será apresentado


def depositar(saldo, valor, extrato):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito:\tR$\t{valor:.2f}\n"
        print('Depósito realizado com sucesso!')
        return saldo, extrato
    else:
        print("Operação falhou! O valor informado é inválido.")
        return saldo, extrato


def sacar(*,saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo

    excedeu_limite = valor > limite

    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque:\tR$\t{valor:.2f}\n"
        numero_saques += 1
        print('Saque realizado com sucesso!')
        return saldo, extrato, limite, numero_saques

    else:
        print("Operação falhou! O valor informado é inválido.")
        return saldo, extrato, limite, numero_saques


def exibir_extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


def nova_conta(agencia, numero_conta, usuarios):
    cpf = input('Informe o CPF do usuário: ')
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print('\nConta criada com sucesso!')
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    print('\nUsuário não encontrado, fluxo encerrado')

def listar_contas(contas):
    print('='*40)
    for conta in contas:
        linha = f'''Agência:\t{conta['agencia']}\nC/C:\t{conta['numero_conta']}\nTitular:\t{conta['usuario']['nome']}'''
        print('='*40)
        print(textwrap.dedent(linha))


def novo_usuario(usuarios):
    print('\n')
    cpf = input('CPF: ')
    usuario = filtrar_usuario(cpf, usuarios)
    if usuario:
        print('\nJá existe usuário com esse CPF!')
        return

    nome = input('Nome:')
    data_nascimento = input('Data de nascimento: ')
    endereco = input('Endereço(logradouro, nro - bairro - cidade/sigla estado): ')

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})

    print("CPF adicionado com sucesso")


def listar_usuarios(usuarios):
    for user in usuarios:
        print(f'{user}//')


def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario['cpf'] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None


LIMITE_SAQUES = 3
AGENCIA = '0001'

saldo = 0
limite = 500
extrato = ""
numero_saques = 0

usuarios = [] # adicionado CPF
contas = [] # adicionado informações da conta (agência, num_conta, nome_usuário)


while True:

    opcao = menu()

    if opcao == "d": #depositar
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = depositar(saldo, valor, extrato)

    elif opcao == "s": #sacar
        valor = float(input("Informe o valor do saque: "))

        saldo, extrato, limite, numero_saques = sacar(saldo=saldo, valor=valor, extrato=extrato, limite=limite, numero_saques=numero_saques, limite_saques=LIMITE_SAQUES)

    elif opcao == "e": #extrato
        exibir_extrato(saldo, extrato=extrato)

    elif opcao == "nu": # novo usuário
        novo_usuario(usuarios)

    elif opcao == "nc": #nova conta
        numero_conta = len(contas) + 1
        conta = nova_conta(AGENCIA, numero_conta, usuarios)

        if conta:
            contas.append(conta)

    elif opcao == "lc": #listar contas
        listar_contas(contas)

    elif opcao == "lu": # listar usuários
        listar_usuarios(usuarios)

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")