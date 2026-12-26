#Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando o usuário digitar o valor 999, "
#que é a condição de parada. No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o flag)."

soma = calculo =  0


while True:
    soma = int(input("Digite um numero: "))
    if soma == 999:
        break
    calculo = soma + calculo
print(calculo)