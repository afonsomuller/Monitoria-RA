# Resoluções dos exercicíos propostos na lista 01

# ---------------------------------------------------------------------
# Exercício #1:
# Declare uma variável com o texto "Programar em Python é muito bom",
# E a imprima na tela o conteúdo da variável.

# Declara-se a variável com a string desejada:
texto = "Programar em Python é muito bom" 
# Imprime na tela o valor armazenado na váriavel
print(texto)
# ---------------------------------------------------------------------

# Exercício #2:
# Faça um programa que leia 4 notas de um estudante
# E imprima na tela a média das notas.
# (Eu gosto desse então ele voltará em outras listas no futuro :p)

# Declara-se 4 variáveis para armazenar cada uma das notas,
# A função "input" recebe os dados digitados pelo teclado em cada uma das variáveis
nota1 = float(input("Digite a Primeira nota: "))
nota2 = float(input("Digite a Segunda nota: "))
nota3 = float(input("Digite a Terceira nota: "))
nota4 = float(input("Digite a Quarta nota: "))
# Declara-se a variável média e faz o calculo da média das notas
media = (nota1 + nota2 + nota3 + nota4) / 4
# Imprime na tela o valor armazenado na variável "média"
print(media)

# ---------------------------------------------------------------------

# Exercício #3:
# Escreva um algorítmo que leia do teclado um valor em reais
# E converta para dólares.

# Declare uma variável para o valor do dolar:
COTACAO_DOLAR = 5.42
# Alternativamente, pode-se pedir para o usuário digitar o valor da cotação do dia
# Nota: O Python não tem o conceito de constante, mas por convenção, constantes
# são declaradas com o nome todo em letras maiúsculas

# Peça para o usuário digitar o valor a ser convertido:
valor = float(input("Digite o valor a ser convertido: "))
# Faça o cálculo da conversão
valor_convertido = valor / COTACAO_DOLAR
# Imprima o valor na tela:
print(valor_convertido)

# --------------------------------------------------------------------

# Exercício #4:
# Escreva um algorítmo que faça o calculo de uma pessoa sabendo seu ano de nascimento

# Peça ao usuário digitar seu ano de nascimento:
ano_nascimento = int(input("Digite seu ano de nascimento: "))

# Peça ao usuário digitar o ano atual:
ano_atual = int(input("Digite o ano atual: "))

# Faça a conta para calcular a idade:
idade = ano_atual - ano_nascimento

# Imprima na tela
print(idade)
# Nota: Esse algorítmo não leva em consideração o mês nem dia de nascimento.
# Fazer um algorítmo que faça essa conta pode ser um desafio para você!

# --------------------------------------------------------------------

# Exercício #5:
# Crie uma expressão que calcule sua idade em meses.

# Peça ao usuário digitar sua idade:
idade = int(input("Digite sua idade: "))

# Faça a conta para calcular os meses:
idade_meses = idade * 12

# Imprima o resultado na tela
print(idade_meses)

# --------------------------------------------------------------------

# Exercício #6:
# Escreva um algorítmo para calcular o valor, em reais, que deve ser pago
# por um cliente de uma locadora de carros, sabendo que:
# - O valor de locação do carro é R$100,00 por dia
# - O cliente pode alugar um carro por vários dias

# Declare a variável com o valor da diária do carro
VALOR_DIARIA = 100.00

# Peça ao usuário que diga quantos dias o carro foi alugado:
dias_aluguel = int(input("Digite quantos dias o carro foi alugado: "))

# Faça o cálculo:
valor_total = dias_aluguel * VALOR_DIARIA

# Imprima na tela o valor total:
print(valor_total)
