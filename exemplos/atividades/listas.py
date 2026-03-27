"""
del lista[posicao] --> excluir item da lista pela posicao
lista.remove(item) --> remover item da lista pelo valor
lista.append(item) --> adicionar item na ultima posicao da lista
len(lista)         --> quantidade de itens da lista
lista.count(item)  --> conta quantas vezes o item aparece na lista
"""
# crie um programa que peça ao usuário para digitar 5 nomes. Guarde esses nomes em uma lista e depois mostre todos os nomes digitados.

nomes = []

for i in range(5):
    nome = str(input('Digite o nome da {}ª pessoa: '.format(i+1)))
    nomes.append(nome)

print("Nomes digitados:", nomes)
print("Seu nome ao contrário é:", nomes[4], nomes[3], nomes[2], nomes[1], nomes[0])