def metade(valor, formatar=False):
    valor = valor / 2
    if formatar is True:
        return moeda(valor)
    else:
        return valor


def dobro(valor, formatar=False):
    valor = valor * 2
    if formatar is True:
        return moeda(valor)
    else:
        return valor


def reduzindo(valor, porcentagem, formatar=False):
    aumentar = valor * (porcentagem / 100)
    if formatar is True:
        return moeda(valor - aumentar)
    else:
        return valor - aumentar


def aumentar(valor, porcentagem, formatar=False):
    aumentar = valor * (porcentagem / 100)
    if formatar is True:
        return moeda(valor + aumentar)
    else:
        return valor + aumentar

def moeda(valor):
    moeda = (f'R${valor:.2f}')
    return moeda

def resumo(valor, aumento=0, reducao=0):
    print('--'*20)
    print(f'{"RESUMO DO VALOR":^40}')
    print('--'*20)
    print(f'Preço analisado: \t{moeda(valor)}')
    print(f'Dobro do preço: \t{dobro(valor, True)}')
    print(f'Medate do preço: \t{metade(valor, True)}')
    print(f'{aumento}% de aumento: \t{aumentar(valor, aumento, True)}')
    print(f'{reducao}% de redução: \t{reduzindo(valor, reducao, True)}')
    print('--'*20)