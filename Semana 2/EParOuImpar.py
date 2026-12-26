#Exercício — Verificador de números pares
#Crie uma função chamada eh_par(n) que receba um número inteiro como parâmetro e verifique se ele é par ou ímpar.
#A função deverá retornar True caso o número seja par e False caso seja ímpar.
#Teste sua função com diferentes números, incluindo números negativos e zero.
#Conceitos trabalhados: funções, parâmetros, return, operadores matemáticos e valores booleanos.



def eh_par(n):
    n = n % 2
    if n == 0:
        return True
    else:
        return False

n = int(input("Digite umn numero para saber se é par ou impar: "))
resultado = eh_par(n)
print(resultado)

