# crie um programa que peça 5 numeros e mostre qual é o maior numero digitado

maior = int(input('Digite um numero: '))

for i in range(4):
    number = int(input('Digite um numero: '))

    if number > maior:
        maior = number

print("O maior numero digitado foi", maior)