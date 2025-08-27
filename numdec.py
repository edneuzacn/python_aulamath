#Programa que lê um número DECIMAL e mostra sua porção inteira

import math

decimal = float(input("Digite um numero decimal"))
parte_inteira = math.trunc (decimal)

print(f"A parte_inteira é: {parte_inteira}")