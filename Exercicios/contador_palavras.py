def contador(texto):
    vogais = 'aeiouáéíóúõãâô'
    contador_vogais = 0
    for letra in texto:
        if letra in vogais.lower():
            contador_vogais += 1
    return contador_vogais

def contarcada(texto):
    contagem = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
    for letra in texto:
        if letra in contagem.lower():
            contagem[letra] += 1
    return contagem


while True:
    n = input('Digite um texto: ')
    if n == '' or n.isnumeric():
        print('Você digitou um texto vazio ou numérico. Tente novamente.')
        continue
    contagem_vogais = contarcada(n)
    print(f'O texto digitado possui {contador(n)} vogais.')
    print('Contagem de cada vogal:')
    for vogal, quantidade in contagem_vogais.items():
        print(f'{vogal.upper()}: {quantidade}')
    cont = input('Deseja continuar? (s/n): ')
    if cont.lower() == 'n':
        break
print('Programa encerrado.')