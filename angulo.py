#Faça um programa que leia um angulo qualquer e mostre na tela o seno, cosseno e a tangente desse ângulo
import math
angulo_graus=float(input("Digite um angulo: "))

seno=math.sin(angulo_graus)
cosseno=math.cos(angulo_graus)
tangente=math.tan(angulo_graus)

print(f"seno de {angulo_graus}={seno: 2f}")
print(f"cosseno de {angulo_graus}={cosseno: 2f}")
print(f"tangente de { angulo_graus}={tangente: 2f}")
