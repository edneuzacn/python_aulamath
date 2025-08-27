#Faça um programa que leia o comprimento do cateto oposto e do adjacente de de um triangulo retângulo, calcule e mostre o comprimento da hipotenusa
import math
cateto_oposto=float(input("Digite o comprimento do cateto oposto:"))
cateto_adjacente=float(input("Digite o comprimento do cateto adjacente"))
hipotenusa=math.hypot(cateto_oposto + cateto_adjacente)
print (f"O comprinmento da hipotenusa é:{hipotenusa}")