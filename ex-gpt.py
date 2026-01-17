#Crie uma função chamada par_ou_impar que receba um número inteiro como parâmetro.

#A função deve verificar se o número é par ou ímpar.

#Se for par, retorne a string "Par"; se for ímpar, retorne "Ímpar".

#Teste a função com pelo menos 3 números diferentes e imprima o resultado.

def par_ou_impar(numero):
    if numero %2 ==0:
        print ("Par")
    else:
        print ("Ímpar")


par_ou_impar(7)
par_ou_impar(0)