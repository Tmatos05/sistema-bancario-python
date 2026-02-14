
saldo = 1000
print("======== BANCO DO THIAGO ==========")

while True:
    print("""
    1- Ver saldo
    2- Depositar
    3- Sacar
    4- Sair
    """)

    escolha = int(input("Qual operação você quer realizar: "))

    if escolha == 1:
        print(f"O seu saldo atual é de R$ {saldo}")

    elif escolha == 2:
        dep = int(input("Qual o valor do depósito: "))

        if dep <= 0:
            print("Valor inválido para depósito.")
        else:
            saldo += dep
            print(f"Você depositou R$ {dep}")
            print(f"Saldo atual: R$ {saldo}")

    elif escolha == 3:
        saq = int(input("Qual o valor do saque: "))

        if saq <= 0:
            print("Valor inválido para saque.")
        elif saq > saldo:
            print("Saldo insuficiente!")
        else:
            saldo -= saq
            print(f"Você sacou R$ {saq}")
            print(f"Saldo atual: R$ {saldo}")

    elif escolha == 4:
        print("Obrigado por utilizar o nosso banco")
        break

    else:
        print("Opção inválida! Digite um valor de 1 a 4.")

print("=========== FIM DO SISTEMA ===========")
