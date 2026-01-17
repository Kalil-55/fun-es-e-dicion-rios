#Crie uma função chamada eh_primo que receba um número inteiro.

#A função deve verificar se o número é primo.

#Retorne True se for primo e False se não for.

#Teste a função com alguns números (ex: 2, 7, 9, 15).

def eh_primo(a):
    if a < 2:
        return False  # Números menores que 2 não são primos
    for i in range(2, int(a**0.5) + 1):
        if a % i == 0:
            return False  # Encontrou um divisor, não é primo
    return True  # Não encontrou divisor, é primo

# Testando a função
numeros = [2, 7, 9, 15]
for num in numeros:
    print(f"{num} é primo? {eh_primo(num)}")