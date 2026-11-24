def maior(lista):
    if len(lista) == 0:
        return None

    maior_valor = lista[0]
    for valor in lista:
        if valor > maior_valor:
            maior_valor = valor
    return maior_valor


print(maior([12, 7, 45, 3, 28]))   # 45
print(maior([5, 5, 1]))            # 5 (empate funciona)
print(maior([10, 20, 30]))         # 30 (tamanho diferente funciona)
print(maior([]))                   # None

#usando o max() para encontrar o maior valor da lista
n = [12, 7, 45, 3, 28]
for i in range(len(n)):
    if n[i] == max(n):
        print(f'O maior valor da lista é: {n[i]}')
