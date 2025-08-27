import random
numero_aleatório = random.randrange(0, 100)
print(numero_aleatório)
#imprimir um numero aleatório entrr 0 e 100

numero_aleatório=random.randrange(0,100, 5)
print(numero_aleatório) # sorteia de 5 em 5

lista=["pão", "leite", "batata", "arroz"]
print(random.choice(lista))

print(random.choices(lista, k=2))