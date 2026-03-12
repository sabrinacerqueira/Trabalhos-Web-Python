from usuario import usuario
from livro import livro, livroDigital

class biblioteca:
    listaLivros = {}
    listaUsuarios = {}

    def __init__(self):
            self.listaLivros = {}
            self.listaUsuarios = {}

    def adicionar_livro(self):
            titulo = input ("Cadastre o nome do livro:\n")
            autor = input ("Digite o autor do livro:\n")
            ano = input ("Digite o ano do livro:\n")
            tipo = input("Livro Digital? (s/n): \n")
            
            if(tipo == "s"):
                tamanho = input("Digite o tamanho do arquivo em MB: \n")
                novoLivro = livroDigital(titulo, autor, ano, True, tamanho)
            else:
                novoLivro = livro(titulo,autor,ano,True)
            
            self.listaLivros[titulo]=novoLivro

            print("Livro cadastrado com sucesso!\n")
        
    def cadastrar_usuario(self):
            usuario = input ("Cadastre o nome do usuário:\n")
            matricula = input ("Digite a matrícula do usuário:\n")
            self.listaUsuarios[usuario]=matricula
            print("Usuário cadastrado com sucesso!\n")

    def listar_livros_disponiveis(self):            
            print("---Livros Disponíveis---\n")
            i=1
            for livro in self.listaLivros.values():
                    if livro.disponivel == True:
                        print(f"{i}-{livro}")
                        i+=1

    def listar_livros_emprestados(self, usuario):
            print("---Livros Emprestados---\n")
            i=1
            for livro in usuario.livrosEmprestados:
                if livro.disponivel == False:
                    print(f"{i}-{livro}")
                    i+=1