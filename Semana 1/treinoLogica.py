#Você tem a = 3 e b = 5. Escreva o código que troca os valores (a vira 5 e b vira 3). Depois explique por que a = b seguido de b = a não funciona.

a = 3
b = 5
c = 0
print(f"Antes de trocar os valores, a ={a}, b = {b}, c= {c}")
c = a
a = b
b = c

print(f"Depois de trocar os valores, a= {a}, b= {b}, c= {c}")


#Não funciona pois a partiir do momento que a recebe o valor d b, o valor inicial de a é perdido, e quando b recebe o valro de a ele recebe o valor que ja era de b
