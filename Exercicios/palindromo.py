def palindromo(string):
    string_limpa = ''.join(string.split()).lower()
    if string_limpa == string_limpa[::-1]:
        return True
    elif string_limpa != string_limpa[::-1]:
        return False


n = input('Digite uma palavra ou frase: ')
if n == '' or n.isnumeric():    
    print('Você digitou um texto vazio ou numérico. Tente novamente.')
print(f'A palavra ou frase digitada é um palíndromo? {palindromo(n)}')

