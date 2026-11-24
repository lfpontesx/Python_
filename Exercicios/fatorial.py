
def fatorial(n):
    fatorial = 1
    if n == 0:
        n = 1
    for i in range(1, n+1):
        fatorial *= i
        print(f'{i}! = {fatorial}')
    return fatorial

n = int(input('Digite um valor: '))
fatorial(n)