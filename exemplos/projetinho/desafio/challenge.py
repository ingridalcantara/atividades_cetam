"""
    1. Análise de idade (básico)
        Crie um programa que leia um arquivo chamado 'dados.txt' com o seguinte formato:
            João - 20
            Maria - 17
        O programa deve ler todas as linhas do arquivo;
        separar o nome e a idade;
        mostra na tela se cada pessoa é maior ou menor de idade.

    2. Contagem e estatística (intermediário)
        Utilizando o mesmo arquivo, crie um programa que:
            - conte quantas pessoas são maiores de idade;
            - conte quantas pessoas são menores de idade;
            - mostre o total de pessoas;
            - calcule e mostre a média das idades.

    3. Análise completa (DESAFIO)
        - Crie um programa que leia o arquivo 'dados.txt'
        identifique:
            - a pessoa mais velha
            - a pessoa mais nova
        mostre:
            - nome da pessoa mais velha e a sua idade
            - nome da pessoa mais nova e a sua idade
"""

def add_input():
    arquivos = open("dados.txt", "a")
    nome = input("Qual é o seu nome? ").strip().lower()
    idade = input("Qual é a sua idade? ").strip().lower()
    arquivos.write(f"{nome} - {idade}\n")
    arquivos.close()

def read():
    qtd_maior_idade = 0
    qtd_menor_idade = 0
    soma_idade = 0
    maior_idade = 0
    menor_idade = 5000
    pessoa_nova = ""
    pessoa_velha = ""
    arquivos = open("dados.txt", "r")
    linhas = arquivos.readlines()
    arquivos.close()

    for linha in linhas:
        dados = linha.strip().split(" - ")
        nome = dados[0]
        idade = int(dados[1])
        soma_idade += idade
        if idade >= 18:
            print(f"{nome} é maior de idade")
            qtd_maior_idade += 1
        else:
            print(f"{nome} é menor de idade")
            qtd_menor_idade += 1
        if idade > maior_idade:
            maior_idade = idade
            pessoa_velha = nome
        elif idade < menor_idade:
            menor_idade = idade
            pessoa_nova = nome

    print("\nTotal de pessoas:", len(linhas))
    print("Total de pessoas maiores de idade:" , qtd_maior_idade)
    print("Total de pessoas menores de idade:" , qtd_menor_idade)
    print("Média das idades:" , (soma_idade // len(linhas)))
    print("Nome da pessoa mais velha e a sua idade:", pessoa_velha.capitalize(), "tem", maior_idade, "anos.")
    print("Nome da pessoa mais nova e a sua idade:", pessoa_nova.capitalize(), "tem", menor_idade, "anos.")

add_input()
read()