#usando o laço for para somar os números de 1 até n
def soma_for(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

#Usando a função sum() para somar os números de 1 até n
def soma_sum(n):
    return sum(range(1, n + 1))


n = int(input('Digite um número N: '))
print(f'Soma de 1 até {n} (for): {soma_for(n)}')
print(f'Soma de 1 até {n} (sum): {soma_sum(n)}')