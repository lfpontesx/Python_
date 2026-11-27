def inverter_slicing(palavra):
    return palavra[::-1]



def inverter_for(palavra):
    palavra_invertida = ''
    for letra in palavra:
        palavra_invertida = letra + palavra_invertida
    return palavra_invertida


while True:
    palavra = input("Digite uma palavra (ou 'sair' para encerrar): ").strip()
    if not palavra:
        print("Entrada vazia. Por favor, digite uma palavra.")
        continue
    if not palavra.isalpha():
        print("Entrada inválida. Por favor, digite apenas letras.")
        continue
    if palavra.lower() == 'sair':
        break
    print("Palavra invertida (slicing):", inverter_slicing(palavra))    
    print("Palavra invertida (for):", inverter_for(palavra))
print("Programa encerrado.")