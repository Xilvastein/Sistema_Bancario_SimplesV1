# Menu principal exibido ao usuário
menu = """
==============================
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair
==============================
=> """

# Inicialização de variáveis
saldo = 0
extrato = []
deposito = []  # Lista para armazenar os depósitos realizados
saque = []     # Lista para armazenar os saques realizados
num_de_saques = 0
LIMITE_DE_SAQUES = 3  # Limite de saques diários permitido

# Loop principal do programa
while True:
    opcao = input(menu)  # Usuário escolhe uma opção

    if opcao == "d":
        print('========== Deposito ==========')
        valor_deposito = float(input("Diga o valor a ser depositado:"))

        # Verifica se o valor do depósito é válido
        if valor_deposito <= 0:
            print("Erro, não é possivel depositar valores negativos ou zero.")
        else:
            # Atualiza saldo e salva registro do depósito
            print(f"R${valor_deposito} Depositado com sucesso!")
            print("="*30)
            saldo += valor_deposito
            deposito.append(f"Deposito: R${valor_deposito:.2f}")
            
    elif opcao == "s":
        print("========== Sacar ==========")
        valor_sacado = float(input("Digite o valor do saque:"))

        # Verifica se o valor do saque excede o saldo
        if valor_sacado > saldo:
            print("Saldo da conta insuficiente!")

        # Verifica se o valor do saque é inválido
        elif valor_sacado <= 0:
            print("Erro, não é possivel sacar valores negativos ou zero.")

        # Verifica se o limite de saques diários foi atingido
        elif num_de_saques == LIMITE_DE_SAQUES:
            print("Número de saques de hoje atingido!") 
                
        else:
            # Realiza o saque e registra a operação
            print(f"R${valor_sacado} Sacado com sucesso!")
            print("="*30)
            saldo -= valor_sacado
            saque.append(f"Saque: R${valor_sacado:.2f}")
            num_de_saques += 1

    elif opcao == "e":
        print("========== Extrato ==========")
        
        # Verifica se houve algum depósito ou saque
        if not deposito:
            print("Nenhuma movimentação realizada.")
        else:
            # Mostra o histórico das operações
            for item in deposito + saque:
                print(item)

        # Exibe o saldo atual
        print(f"Seu saldo atual é: R${saldo}")
        print("="*30)

    elif opcao == "q":
        # Encerra o programa
        print("Obrigado e volte sempre!")
        break

    else:
        # Tratamento de opção inválida
        print("Opção inválida, por favor selecione novamente a opção desejada.")