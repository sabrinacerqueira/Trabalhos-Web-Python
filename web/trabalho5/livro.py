
class livro:
    titulo = ""
    autor = ""
    ano = ""
    disponivel = True

    def __init__(self, titulo, autor, ano, disponivel):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.disponivel = disponivel

    def emprestar(self):    
        if(self.disponivel == True):
            self.disponivel = False
            return True
        else: 
            return False
    
    def devolver(self):
        self.disponivel = True

    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.ano})"

class livroDigital(livro):
    tamanhoArquivo = ""

    def __init__(self, titulo, autor, ano, disponivel, tamanhoArquivo):
        super().__init__(titulo, autor, ano, disponivel)
        self.tamanhoArquivo = tamanhoArquivo
        
    def __str__(self):
        return f"{self.titulo} - {self.autor} ({self.ano}) <Digital - tamanho {self.tamanhoArquivo}MB>"