print(f"""
============================================================
            Bem-vindo a calculadora de Salário
============================================================
""")

slBruto = float(input("Digite o seu salário bruto: "))
vt = float(input("Digite o valor que recebe de Vale-transporte: "))
pDesconto = 0.08

desconto = (slBruto*pDesconto)
slLiquido = (slBruto-desconto)-vt

print(f"Seu salário bruto é de {slBruto}, o valor do vale tranposrtte é de {vt}, e o seu salário líquido é de `{slLiquido:.2f}")


