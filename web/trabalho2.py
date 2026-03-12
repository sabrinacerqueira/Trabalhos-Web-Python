import random

print("Advinhe os 5 numeros da sorte:\n")

def numAleatorios():
    lista_pc = []
    i = 1
    while i <= 5:
        numero = random.randint(1, 10)
        if (numero not in lista_pc):
            lista_pc.append(numero)
            i += 1
    return lista_pc
num_pc = numAleatorios()
 
 
def acertos(pc, user):
    pontos = 0
    for n in user:
        if n in pc:
            pontos += 1
    return pontos
 
lista_user = []
x = 1
 
while x <= 5:
    num = int(input("Digite um número: "))
    lista_user.append(num)
    x += 1
num_pc = numAleatorios()
print(f"Números Sorteados: {num_pc}")
 
pontuacao = acertos(num_pc, lista_user)
print(f"Você fez {pontuacao} pontos!")
 
 