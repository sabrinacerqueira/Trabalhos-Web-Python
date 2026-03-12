print("Crie um intervalo com 2 números\n")
num1 = int(input())
num2 = int(input())

print("")

lista = []
lista.append(num1)
lista.append(num2)
lista.sort()


def eh_primo(numero):
    aux = 1
    contador = 0
    while aux <= numero:
        if(numero%aux == 0):
            contador+=1
        aux+=1
    if(contador == 2):
        print(f"O numero {numero} é primo.")
        return True

    else: 
        print(f"O numero {numero} não é primo.")
        return False

resultado1 = eh_primo(num1)
print(resultado1)
print("")
resultado2 = eh_primo(num2)
print(resultado2)
print("")

def percorreIntervalo():
    aux = lista[0]
    aux1 = lista[1]
    while aux < aux1-1:
        aux+=1
        lista.append(aux)

    lista.sort()
    return lista

def contarPrimos():
    aux = 1
    cont = 0
    contPrimos = 0
    num1 = lista[0]
    num2 = lista[-1]

    while num1 <= num2:
        while aux <= num1:
            if(num1%aux == 0):
                cont += 1
            aux += 1
        if(cont == 2):
            contPrimos += 1
        num1 += 1
        aux = 1
        cont = 0
    return contPrimos


def maiorPrimo():
    aux = 1
    cont = 0
    contPrimos = 0
    num1 = lista[0]
    num2 = lista[-1]
    mPrimo = 0

    while num1 <= num2:
        while aux <= num1:
            if(num1%aux == 0):
                cont += 1
            aux += 1
        if(cont == 2):
            contPrimos += 1
            mPrimo = num1
        num1 += 1
        aux = 1
        cont = 0
    return mPrimo

def menorPrimo():
    aux = 1
    cont = 0
    contPrimos = 0
    num1 = lista[0]
    num2 = lista[-1]
    mPrimo = 0

    while num1 <= num2:
        while aux <= num1:
            if(num1%aux == 0):
                cont += 1
            aux += 1
        if(cont == 2):
            contPrimos += 1
            mPrimo = num1
            break
        num1 += 1
        aux = 1
        cont = 0
    return mPrimo

contPrimos = contarPrimos()
maisPrimo = maiorPrimo()
menosPrimo = menorPrimo()

print(f"Quantidade de primos encontrados: {contPrimos}")
print(f"Maior primo do intervalo: {maisPrimo}")
print(f"Menor primo do intervalo: {menosPrimo}")
