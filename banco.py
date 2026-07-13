import sqlite3


class Banco:
    def __init__(self):
        self.conexao = sqlite3.connect("biblioteca.db")
        self.cursor = self.conexao.cursor()
        self.criar_tabelas()

    # ==========================
    # CRIAÇÃO DAS TABELAS
    # ==========================
    def criar_tabelas(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS professores(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS emprestimos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pessoa TEXT NOT NULL,
            livro TEXT NOT NULL
        )
        """)

        self.conexao.commit()

    # ==========================
    # LIVROS
    # ==========================

    def cadastrar_livro(self, titulo, autor):
        self.cursor.execute(
            "INSERT INTO livros(titulo,autor) VALUES (?,?)",
            (titulo, autor)
        )
        self.conexao.commit()

    def listar_livros(self):
        self.cursor.execute("SELECT * FROM livros")
        return self.cursor.fetchall()

    def editar_livro(self, id_livro, titulo, autor):
        self.cursor.execute(
            "UPDATE livros SET titulo=?, autor=? WHERE id=?",
            (titulo, autor, id_livro)
        )
        self.conexao.commit()

    def excluir_livro(self, id_livro):
        self.cursor.execute(
            "DELETE FROM livros WHERE id=?",
            (id_livro,)
        )
        self.conexao.commit()

    # ==========================
    # ALUNOS
    # ==========================

    def cadastrar_aluno(self, nome):
        self.cursor.execute(
            "INSERT INTO alunos(nome) VALUES(?)",
            (nome,)
        )
        self.conexao.commit()

    def listar_alunos(self):
        self.cursor.execute("SELECT * FROM alunos")
        return self.cursor.fetchall()

    def editar_aluno(self, id_aluno, nome):
        self.cursor.execute(
            "UPDATE alunos SET nome=? WHERE id=?",
            (nome, id_aluno)
        )
        self.conexao.commit()

    def excluir_aluno(self, id_aluno):
        self.cursor.execute(
            "DELETE FROM alunos WHERE id=?",
            (id_aluno,)
        )
        self.conexao.commit()

    # ==========================
    # PROFESSORES
    # ==========================

    def cadastrar_professor(self, nome):
        self.cursor.execute(
            "INSERT INTO professores(nome) VALUES(?)",
            (nome,)
        )
        self.conexao.commit()

    def listar_professores(self):
        self.cursor.execute("SELECT * FROM professores")
        return self.cursor.fetchall()

    def editar_professor(self, id_professor, nome):
        self.cursor.execute(
            "UPDATE professores SET nome=? WHERE id=?",
            (nome, id_professor)
        )
        self.conexao.commit()

    def excluir_professor(self, id_professor):
        self.cursor.execute(
            "DELETE FROM professores WHERE id=?",
            (id_professor,)
        )
        self.conexao.commit()

    # ==========================
    # EMPRÉSTIMOS
    # ==========================

    def realizar_emprestimo(self, pessoa, livro):
        self.cursor.execute(
            "INSERT INTO emprestimos(pessoa,livro) VALUES(?,?)",
            (pessoa, livro)
        )
        self.conexao.commit()

    def listar_emprestimos(self):
        self.cursor.execute("SELECT * FROM emprestimos")
        return self.cursor.fetchall()

    # ==========================
    # FECHAR BANCO
    # ==========================

    def fechar(self):
        self.conexao.close()