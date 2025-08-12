
menu = """
==============================
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [q] Sair
==============================
=> """
saldo = 0
limite = 500
extrato = []
deposito =[]
saque = []
num_de_saques = 0
LIMITE_DE_SAQUES = 3

while True:
    opcao = input(menu) 

    if opcao == "d":
        print('========== Deposito ==========')
        valor_deposito = float(input("Diga o valor a ser depositado:"))
        if valor_deposito <= 0:
            print("Erro, não é possivel depositar valores negativos ou zero.")
        else:
            print(f"R${valor_deposito} Depositado com sucesso!")
            print("="*30)
            saldo+= valor_deposito 
            deposito.append(f"Deposito: R${valor_deposito:.2f}")
            
    
    elif opcao == "s":
        print("========== Sacar ==========")
        valor_sacado = float(input("Digite o valor do saque:"))
        if valor_sacado <= 0:
            print("Erro, não é possivel sacar valores negativos ou zero.")
        else:
            print(f"R${valor_sacado} Sacado com sucesso!")
            print("="*30)
            saldo -= valor_sacado

            saque.append(f"Saque: R${valor_sacado:.2f}")

    elif opcao == "e":
        print("========== Extrato ==========")
        if not deposito:
            print("Nenhuma movimentação realizada.")
        else:
            for item in deposito + saque:
                print(item)
        print(f"Seu saldo atual é: R${saldo}")
        print("="*30)

    elif opcao == "q":
        print("Obrigado e volte sempre!")
        break

    else:
        print("Opção inválida, por favor selecione novamente a opção desejada.")