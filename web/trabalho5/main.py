from biblioteca import biblioteca
from usuario import usuario

b1 = biblioteca()
u1 = usuario("admin", 1)

op="0"

while op!="7":
    print("")
    print("1. Cadastrar livro\n" \
          "2. Cadastrar usuário\n" \
    "3. Realizar empréstimo\n" \
    "4. Devolver livro\n" \
    "5. Listar livros disponíveis\n" \
    "6. Listar livros emprestados\n" \
    "7. Sair\n")

    op=input("Escolha a opção desejada\n")

    
    if(op=="1"):
        b1.adicionar_livro()

    if(op=="2"):
        b1.cadastrar_usuario()
    
    if(op=="3"):
        u1.pegarEmprestado(b1)
        
    if(op=="4"):
        u1.devolverLivro()

    if(op=="5"):
        b1.listar_livros_disponiveis()

    if(op=="6"):
        b1.listar_livros_emprestados(u1)

    if(op=="7"):
        break

