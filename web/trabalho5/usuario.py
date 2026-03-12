

class usuario:
    nome = ""
    matricula = ""
    livrosEmprestados = []

    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula
        self.livrosEmprestados = []

    def pegarEmprestado(self, biblioteca):
        nomeLivro = input("Digite o livro desejado:\n")

        if nomeLivro in biblioteca.listaLivros:
            livro = biblioteca.listaLivros[nomeLivro]

            if livro.disponivel:    
                livro.emprestar()
                self.livrosEmprestados.append(livro)
                print(f"O livro {livro.titulo} foi emprestado com sucesso!\n")
                
            
            else:
                print(f"O livro {livro.titulo} não está disponível no momento.\n")
                return
        else:
            print("Livro não encontrado.\n")
                

    def devolverLivro(self):
        nomeLivro = input("Digite o livro que deseja devolver:\n")

        for livro in self.livrosEmprestados:
            if livro.titulo == nomeLivro:
                livro.devolver()
                self.livrosEmprestados.remove(livro)
                print(f"O livro {livro.titulo} foi devolvido com sucesso!\n")
                return

    print("Livro não encontrado entre os emprestados.\n")
    
    def __str__(self):
        return f"{self.nome} - {self.matricula}"