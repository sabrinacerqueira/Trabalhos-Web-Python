
contatos = {}
op="0"

while op!="5":
    print("")
    print("1. Cadastrar contato\n" \
    "2. Buscar contato\n" \
    "3. Excluir contato\n" \
    "4. Listar todos os contatos\n" \
    "5. Sair\n")

    op=input("Escolha a opção desejada\n")

    if(op=="1"):
        nome = input("Digite o nome do contato:\n")
        telefone = input("Digite o número do contato:\n")

        contatos[nome]=telefone
    
    if(op=="2"):
        nomeBuscado = input("Busque o nome do contato:\n")
        if nomeBuscado in contatos:
            print(f"Telefone: {contatos[nomeBuscado]}")
        else:
            print("Contato não encontrado.\n")
        
    if(op=="3"):
        nomeDeletado = input("Digite o contato a ser deletado\n")
        if nomeDeletado in contatos:
            del contatos[nomeDeletado]
            print(f"Contato {nomeDeletado} excluído com sucesso.\n")
        else:
            print("Contato não encontrado.\n")
        
    if(op=="4"):
        print(contatos)
              
    if(op=="5"):
        break
