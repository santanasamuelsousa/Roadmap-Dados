print("""
=====================================================================

                Verifique se um numero é PAR ou IMPAR

=====================================================================
""")

number = int(input("Digite um numero inteiro: "))

result= number%2

if result==1:
    print("Seu numero é IMPAR")
else:
    print("Seu numeroé PAR")