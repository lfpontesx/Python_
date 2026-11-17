import moeda

n = int(input('Digite um valor: '))
print(f'O dobro de {n} e {(moeda.dobro(n))}')
print(f'A metade de {n} e {(moeda.metade(n))}')
print(f'Aumentando 10%, temos {(moeda.aumentar(n, 10))}')
print(f'Reduzindo 13%, temos {(moeda.reduzindo(n, 13))}')