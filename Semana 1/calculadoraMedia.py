print(f"""
============================================================
            Bem-vindo a calculadora de média
============================================================
""")
n1 = float(input("Digite sua primeira nota no semestre: "))

n2 = float(input("Digite sua segunda nota no semestre: "))

n3 = float(input("Digite sua terceira nota no semestre: "))


media = (n1 +n2 +n3)/3

print(f"suas notas digitadas foram {n1}, {n2} e {n3} e a soma dessas notas é de {n1 + n2 + n3} e a média final é de {media:.1f}")
