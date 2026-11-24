def parimp(n = 0 ):

    if n % 2 == 0:
        print(f'{n} é PAR!')

    else:
        print(f'{n} é IMPAR!')


while True:
    n = int(input('Digite um valor: '))
    print(parimp(n))
    cont = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]    
    if cont == 'N':
        break
print('Fim do programa! Até logo!')