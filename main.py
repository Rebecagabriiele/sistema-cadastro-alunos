print("------------------------------------------------------------------------------")
print("SISTEMA DE CADASTRO DE ALUNO")
print("------------------------------------------------------------------------------")

opcao = 0
alunos = {}

while opcao != 4:

 print ("""1 - CADASTRAR ALUNO
2 - BUSCAR ALUNO
3 - LISTAR ALUNO
4 - SAIR""")

 opcao =  int(input("Escolha uma opção: "))

 if opcao == 1:
      print("Cadastrando aluno...")

      nome = input("Digite o nome do aluno: ")
      matricula = input("Digite a matrícula do aluno: ")
      idade = input("Digite a idade do aluno: ")
      email = input("Digite o email do aluno: ")
      curso = input("Digite o curso do aluno: ")

      alunos[matricula] = {
          "nome": nome,
          "idade": idade,
          "email": email,
          "curso": curso
      }

      print(f"Aluno {nome} cadastrado com sucesso!")

 elif opcao == 2:
      print("Buscando aluno...")

      print("Digite a matrícula do aluno que deseja buscar: ")
      matricula_busca = input("Matrícula: ")

      if matricula_busca in alunos:
          aluno = alunos[matricula_busca]
          print(f"Aluno encontrado:")
          print(f"Nome: {aluno['nome']}")
          print(f"Idade: {aluno['idade']}")
          print(f"Email: {aluno['email']}")
          print(f"Curso: {aluno['curso']}")
      else:
          print(f"Aluno com matrícula {matricula_busca} não encontrado.")

 elif opcao == 3:
      print("Listando aluno...")
      if not alunos:     
          print("Nenhum aluno cadastrado.")
      else:
          for matricula, aluno in alunos.items():
              print(f"Matrícula: {matricula}")
              print(f"Nome: {aluno['nome']}")
              print(f"Idade: {aluno['idade']}")
              print(f"Email: {aluno['email']}")
              print(f"Curso: {aluno['curso']}")
              print("--------------------------------------------------")

 elif opcao == 4:
      print("Saindo do sistema...")

 else:
      print("Opção inválida. Tente novamente.")

   
