#Imagine que você quer controlar seus gastos durante uma semana.

#Crie um programa que:
#1. Pergunte ao usuário quanto ele gastou em cada um dos 7 dias.
#2. Utilize um for para repetir a pergunta 7 vezes.
#3. Utilize um acumulador para somar todas as despesas.
#4. Ao final, mostre o total gasto durante a semana.
soma_total = 0
for gastos in range(0,7):
    soma = float(input("Digite o valor gasto na semana{}"))
    soma_total = soma + soma_total
print(f"A soma foi de {soma_total:.2f}")