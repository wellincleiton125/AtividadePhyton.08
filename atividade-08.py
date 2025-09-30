# Atividade 08

# Peça ao usuário:
# Nome
# Ano de nascimento
# Calcule sua idade aproximada e mostre a mensagem:
# ___, você tem ___ anos.

nome = input("Digite seu nome: ")
ano_de_nascimento = int(input("qual o ano do seu nascimento?: "))
idade = 2025 - ano_de_nascimento
print(f"{nome}, você tem {idade} anos.")