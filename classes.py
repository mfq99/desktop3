from abc import ABC, abstractmethod


# =====================================
# CLASSE ABSTRATA
# =====================================

class Pessoa(ABC):

    def __init__(self, nome):
        self.nome = nome

    @abstractmethod
    def apresentar(self):
        pass


# =====================================
# HERANÇA
# =====================================

class Aluno(Pessoa):

    def apresentar(self):
        return f"Aluno: {self.nome}"


class Professor(Pessoa):

    def apresentar(self):
        return f"Professor: {self.nome}"


# =====================================
# LIVRO
# =====================================

class Livro:

    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def __str__(self):
        return f"{self.titulo} - {self.autor}"


# =====================================
# COMPOSIÇÃO
# =====================================

class Biblioteca:

    def __init__(self, nome):
        self.nome = nome
        self.livros = []

    def adicionar_livro(self, livro):
        self.livros.append(livro)

    def remover_livro(self, livro):
        if livro in self.livros:
            self.livros.remove(livro)

    def listar_livros(self):

        if len(self.livros) == 0:
            print("\nNenhum livro cadastrado.")
            return

        print("\n===== LIVROS =====")

        for i, livro in enumerate(self.livros, start=1):
            print(f"{i}. {livro}")


# =====================================
# ASSOCIAÇÃO
# =====================================

class Emprestimo:

    def __init__(self, pessoa, livro):
        self.pessoa = pessoa
        self.livro = livro

    def mostrar(self):
        return f"{self.pessoa.nome} pegou emprestado '{self.livro.titulo}'"


# =====================================
# DEPENDÊNCIA
# =====================================

class Relatorio:

    def gerar(self, banco):

        print("\n========== RELATÓRIO ==========")

        livros = banco.listar_livros()

        if len(livros) == 0:
            print("Nenhum livro cadastrado.")
        else:
            print("\nLivros:")

            for livro in livros:
                print(f"{livro[0]} - {livro[1]} ({livro[2]})")

        alunos = banco.listar_alunos()

        if len(alunos) > 0:

            print("\nAlunos:")

            for aluno in alunos:
                print(f"{aluno[0]} - {aluno[1]}")

        professores = banco.listar_professores()

        if len(professores) > 0:

            print("\nProfessores:")

            for professor in professores:
                print(f"{professor[0]} - {professor[1]}")

        emprestimos = banco.listar_emprestimos()

        if len(emprestimos) > 0:

            print("\nEmpréstimos:")

            for e in emprestimos:
                print(f"{e[0]} - {e[1]} -> {e[2]}")