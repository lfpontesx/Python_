def menor(lista):
    if len(lista) == 0:
        return None
    
    menor_valor = lista[0]
    for valor in lista:
        if valor < menor_valor:
            menor_valor = valor
    return menor_valor



def maior(lista):
    if len(lista) == 0:
        return None

    maior_valor = lista[0]
    for valor in lista:
        if valor > maior_valor:
            maior_valor = valor
    return maior_valor

def posição_maior(lista):
    if len (lista) == 0:
        return None 
    
    for n in range(len(lista)):
        if lista[n] == maior(lista):
            return n
    
    


n1 = [12, 7, 45, 3, 28, 45, 10, 5] 

print(f'O maior valor da lista é: {maior(n1)}') 
print(f'O menor valor da lista é: {menor(n1)}')
print(f'A posição do maior valor da lista é: {posição_maior(n1)}')


#usando o max() para encontrar o maior valor da lista
n = [12, 7, 45, 3, 28]
print(f'O maior valor da lista é: {max(n)}')