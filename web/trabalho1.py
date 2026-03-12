limiteMochila = 23.0
pesoTotal = 0.0
itensAdicionados = []
item = 0.0
peso = 0.0

nome = input("Digite seu nome: ")

while True:
    print("Digite 'fim' para encerrar o programa.\n")
    
    item = input ("Digite o nome do item:")
    if(item == "fim"):
        break
    else:
        itensAdicionados.append(item)
    
        peso = float(input ("Digite o peso do item:"))
    
    if((pesoTotal+peso) > limiteMochila):
        print("Espaço insuficiente\n")
    
    else:
        pesoTotal+=peso
        
print(f"\n Seu Nome é: {nome}\n Peso total da mochila: {round(pesoTotal)}kg\n Espaço restante: {round(limiteMochila - pesoTotal)}kg\n Lista de itens adicionados:{itensAdicionados}")