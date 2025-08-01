
x = float(input("Digite o valor de x: "))
y = float(input("Digite o valor de y: "))

if x > 0 and y > 0:
    print("O ponto está no 1º Quadrante.")
elif x < 0 and y > 0:
    print("O ponto está no 2º Quadrante.")
elif x < 0 and y < 0:
    print("O ponto está no 3º Quadrante.")
elif x > 0 and y < 0:
    print("O ponto está no 4º Quadrante.")
else:
    print("O ponto está sobre um dos eixos ou na origem.")
