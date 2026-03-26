import random
import string

while True:
    try:
        quantidadeSenhas = int(input('Quantas senhas você quer?\n'))
        break
    except:
        print('Digite apenas valores numéricos no campo anterior')

quantidade = 0

while quantidade < quantidadeSenhas:
    while True:
        try:
            tamanho = int(input('Quantos caracteres você quer que sua senha tenha?\n'))
            break
        except:
            print('Digite apenas valores numéricos no campo anterior')

    caracteres = string.ascii_letters + string.digits + string.punctuation

    senha = ''

    for i in range(tamanho):
        senha += random.choice(caracteres)

    print(f'A senha gerada é {senha}')

    quantidade = quantidade + 1