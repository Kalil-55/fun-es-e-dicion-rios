#Escreva uma função que simule um caixa eletrônico. A função saque deve receber o saldo atual da conta e o valor do saque. Ela deve verificar se o saldo é suficiente para o saque. Se for, deve imprimir 'Saque de R$ [valor] realizado com sucesso!' e o novo saldo. Se não for, deve imprimir 'Saldo insuficiente.' e o saldo atual. Chame a função para dois cenários: um com saque válido e outro com saque inválido.

def saque(saldo_atual, valor_saque):
    if valor_saque <= saldo_atual:
        saldo_atual -= valor_saque
        print(f"Saque de R$ {valor_saque:.2f} realizado com sucesso!")
        print(f"Novo saldo: R$ {saldo_atual:.2f}\n")
    else:
        print("Saldo insuficiente.")
        print(f"Saldo atual: R$ {saldo_atual:.2f}\n")
    return saldo_atual