menu = """
===== MENU =====

[1] - Depositar
[2] - Sacar
[3] - Extrato
[4] - Sair

================
"""

saldo = 0.0
limite = 500
numero_saques = 0
extrato = ""
LIMITE_SAQUES = 3

while True:
    print (menu)
    opcao = int(input("Digite a opção que deseja: "))

    if opcao == 1:
        valor = float(input("Informe o valor do depósito: "))

        if valor > 0:
            saldo += valor
            extrato += (f"Depósito: R$ {valor:.2f}\n")
            print (f"Depósito: R$ {valor:.2f}\n")
            

        else:
            print("Operação Falhou! O valor informado é inválido")

    elif opcao == 2:
        valor = float(input("Informe o valor que deseja sacar: "))
        
        excedeu_saldo = valor > saldo
        excedeu_limite = valor > limite
        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print ("Saldo Insuficiente!")
        
        elif excedeu_limite:
            print("Não é possível realizar saques acima do seu valor de limite (R$ 500,00)")

        elif excedeu_saques:
            print("Excedeu o limite de saques diários")

        elif valor > 0: 
            saldo -= valor
            numero_saques += 1
            extrato += (f"Saque: {valor:.2f}\n")
            print (f"Saque: R$ {valor:.2f}\n")
        
        else:
            print("Operação falhou! Informe valores válidos")


    elif opcao == 3:
        print ("========== EXTRATO ==========\n")
        print ("Não foi realizada movimentações!" if not extrato else extrato)
        print (f"Saldo: {saldo:.2f}\n")
        print ("=============================")
    elif opcao == 4:
        break

    else:
        print("Digite uma opção válida")
