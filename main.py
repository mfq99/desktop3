from banco import Banco
from classes import *

# ===========================
# INICIALIZAÇÃO
# ===========================

banco = Banco()
biblioteca = Biblioteca("Biblioteca Central")
relatorio = Relatorio()

# ===========================
# MENU
# ===========================

while True:

    print("\n======================================")
    print("      SISTEMA DE BIBLIOTECA")
    print("======================================")
    print("1  - Cadastrar Livro")
    print("2  - Listar Livros")
    print("3  - Editar Livro")
    print("4  - Excluir Livro")
    print("--------------------------------------")
    print("5  - Cadastrar Aluno")
    print("6  - Listar Alunos")
    print("7  - Editar Aluno")
    print("8  - Excluir Aluno")
    print("--------------------------------------")
    print("9  - Cadastrar Professor")
    print("10 - Listar Professores")
    print("11 - Editar Professor")
    print("12 - Excluir Professor")
    print("--------------------------------------")
    print("13 - Realizar Empréstimo")
    print("14 - Listar Empréstimos")
    print("--------------------------------------")
    print("15 - Gerar Relatório")
    print("0  - Sair")

    opcao = input("\nEscolha uma opção: ")

    # =====================================
    # CADASTRAR LIVRO
    # =====================================

    if opcao == "1":

        titulo = input("Título: ")
        autor = input("Autor: ")

        banco.cadastrar_livro(titulo, autor)

        print("\nLivro cadastrado com sucesso!")

    # =====================================
    # LISTAR LIVROS
    # =====================================

    elif opcao == "2":

        livros = banco.listar_livros()

        if len(livros) == 0:
            print("\nNenhum livro cadastrado.")
        else:

            print("\n===== LIVROS =====")

            for livro in livros:
                print(
                    f"ID: {livro[0]} | "
                    f"Título: {livro[1]} | "
                    f"Autor: {livro[2]}"
                )
    
    # =====================================
    # EDITAR LIVRO
    # =====================================

    elif opcao == "3":

        livros = banco.listar_livros()

        if len(livros) == 0:
            print("\nNenhum livro cadastrado.")
            continue

        print("\n===== LIVROS =====")

        for livro in livros:
            print(f"{livro[0]} - {livro[1]} ({livro[2]})")

        try:
            id_livro = int(input("\nDigite o ID do livro: "))
        except ValueError:
            print("ID inválido.")
            continue

        titulo = input("Novo título: ")
        autor = input("Novo autor: ")

        banco.editar_livro(id_livro, titulo, autor)

        print("\nLivro atualizado com sucesso!")

    # =====================================
    # EXCLUIR LIVRO
    # =====================================

    elif opcao == "4":

        livros = banco.listar_livros()

        if len(livros) == 0:
            print("\nNenhum livro cadastrado.")
            continue

        print("\n===== LIVROS =====")

        for livro in livros:
            print(f"{livro[0]} - {livro[1]} ({livro[2]})")

        try:
            id_livro = int(input("\nDigite o ID do livro que deseja excluir: "))
        except ValueError:
            print("ID inválido.")
            continue

        banco.excluir_livro(id_livro)

        print("\nLivro excluído com sucesso!")

    # =====================================
    # CADASTRAR ALUNO
    # =====================================

    elif opcao == "5":

        nome = input("Nome do aluno: ")

        banco.cadastrar_aluno(nome)

        print("\nAluno cadastrado com sucesso!")

    # =====================================
    # LISTAR ALUNOS
    # =====================================

    elif opcao == "6":

        alunos = banco.listar_alunos()

        if len(alunos) == 0:
            print("\nNenhum aluno cadastrado.")
        else:

            print("\n===== ALUNOS =====")

            for aluno in alunos:
                print(f"ID: {aluno[0]} | Nome: {aluno[1]}")

    # =====================================
    # EDITAR ALUNO
    # =====================================

    elif opcao == "7":

        alunos = banco.listar_alunos()

        if len(alunos) == 0:
            print("\nNenhum aluno cadastrado.")
            continue

        print("\n===== ALUNOS =====")

        for aluno in alunos:
            print(f"{aluno[0]} - {aluno[1]}")

        try:
            id_aluno = int(input("\nDigite o ID do aluno: "))
        except ValueError:
            print("ID inválido.")
            continue

        nome = input("Novo nome: ")

        banco.editar_aluno(id_aluno, nome)

        print("\nAluno atualizado com sucesso!")

    # =====================================
    # EXCLUIR ALUNO
    # =====================================

    elif opcao == "8":

        alunos = banco.listar_alunos()

        if len(alunos) == 0:
            print("\nNenhum aluno cadastrado.")
            continue

        print("\n===== ALUNOS =====")

        for aluno in alunos:
            print(f"{aluno[0]} - {aluno[1]}")

        try:
            id_aluno = int(input("\nDigite o ID do aluno: "))
        except ValueError:
            print("ID inválido.")
            continue

        banco.excluir_aluno(id_aluno)

        print("\nAluno excluído com sucesso!")

    # =====================================
    # CADASTRAR PROFESSOR
    # =====================================

    elif opcao == "9":

        nome = input("Nome do professor: ")

        banco.cadastrar_professor(nome)

        print("\nProfessor cadastrado com sucesso!")

    # =====================================
    # LISTAR PROFESSORES
    # =====================================

    elif opcao == "10":

        professores = banco.listar_professores()

        if len(professores) == 0:
            print("\nNenhum professor cadastrado.")
        else:

            print("\n===== PROFESSORES =====")

            for professor in professores:
                print(f"ID: {professor[0]} | Nome: {professor[1]}")

    # =====================================
    # EDITAR PROFESSOR
    # =====================================

    elif opcao == "11":

        professores = banco.listar_professores()

        if len(professores) == 0:
            print("\nNenhum professor cadastrado.")
            continue

        print("\n===== PROFESSORES =====")

        for professor in professores:
            print(f"{professor[0]} - {professor[1]}")

        try:
            id_professor = int(input("\nDigite o ID do professor: "))
        except ValueError:
            print("ID inválido.")
            continue

        nome = input("Novo nome: ")

        banco.editar_professor(id_professor, nome)

        print("\nProfessor atualizado com sucesso!")

    # =====================================
    # EXCLUIR PROFESSOR
    # =====================================

    elif opcao == "12":

        professores = banco.listar_professores()

        if len(professores) == 0:
            print("\nNenhum professor cadastrado.")
            continue

        print("\n===== PROFESSORES =====")

        for professor in professores:
            print(f"{professor[0]} - {professor[1]}")

        try:
            id_professor = int(input("\nDigite o ID do professor: "))
        except ValueError:
            print("ID inválido.")
            continue

        banco.excluir_professor(id_professor)

        print("\nProfessor excluído com sucesso!")


    # =====================================
    # REALIZAR EMPRÉSTIMO
    # =====================================

    elif opcao == "13":

        alunos = banco.listar_alunos()
        livros = banco.listar_livros()

        if len(alunos) == 0:
            print("\nNenhum aluno cadastrado.")
            continue

        if len(livros) == 0:
            print("\nNenhum livro cadastrado.")
            continue

        print("\n===== ALUNOS =====")

        for aluno in alunos:
            print(f"{aluno[0]} - {aluno[1]}")

        try:
            id_aluno = int(input("\nDigite o ID do aluno: "))
        except ValueError:
            print("ID inválido.")
            continue

        aluno_escolhido = None

        for aluno in alunos:
            if aluno[0] == id_aluno:
                aluno_escolhido = aluno
                break

        if aluno_escolhido is None:
            print("Aluno não encontrado.")
            continue

        print("\n===== LIVROS =====")

        for livro in livros:
            print(f"{livro[0]} - {livro[1]}")

        try:
            id_livro = int(input("\nDigite o ID do livro: "))
        except ValueError:
            print("ID inválido.")
            continue

        livro_escolhido = None

        for livro in livros:
            if livro[0] == id_livro:
                livro_escolhido = livro
                break

        if livro_escolhido is None:
            print("Livro não encontrado.")
            continue

        banco.realizar_emprestimo(
            aluno_escolhido[1],
            livro_escolhido[1]
        )

        print("\nEmpréstimo realizado com sucesso!")

    # =====================================
    # LISTAR EMPRÉSTIMOS
    # =====================================

    elif opcao == "14":

        emprestimos = banco.listar_emprestimos()

        if len(emprestimos) == 0:
            print("\nNenhum empréstimo realizado.")
        else:

            print("\n===== EMPRÉSTIMOS =====")

            for emp in emprestimos:
                print(
                    f"ID: {emp[0]} | "
                    f"Pessoa: {emp[1]} | "
                    f"Livro: {emp[2]}"
                )

    # =====================================
    # RELATÓRIO
    # =====================================

    elif opcao == "15":

        relatorio.gerar(banco)

    # =====================================
    # SAIR
    # =====================================

    elif opcao == "0":

        banco.fechar()

        print("\nSistema encerrado com sucesso!")
        break

    # =====================================
    # OPÇÃO INVÁLIDA
    # =====================================

    else:

        print("\nOpção inválida!")